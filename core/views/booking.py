from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from core.models import Room, Booking, Service, BookingService, Payment
from django.utils import timezone
import datetime

def index(request):
    rooms = Room.objects.filter(status='READY')
    return render(request, 'core/index.html', {'rooms': rooms})

@login_required
def book_room(request, room_id):
    room = get_object_or_404(Room, id=room_id)
    services = Service.objects.all()
    
    if request.method == 'POST':
        check_in = request.POST.get('check_in')
        check_out = request.POST.get('check_out')
        selected_services = request.POST.getlist('services')
        
        # Simplistic date validation for demo
        try:
            ci_date = datetime.datetime.strptime(check_in, '%Y-%m-%d').date()
            co_date = datetime.datetime.strptime(check_out, '%Y-%m-%d').date()
        except ValueError:
            messages.error(request, 'Ngày không hợp lệ.')
            return redirect('book_room', room_id=room_id)
            
        if ci_date >= co_date:
            messages.error(request, 'Ngày trả phòng phải sau ngày nhận phòng.')
            return redirect('book_room', room_id=room_id)
            
        nights = (co_date - ci_date).days
        total_room_price = room.price_per_night * nights
        
        # For demo: 30% deposit
        deposit = float(total_room_price) * 0.3
        
        booking = Booking.objects.create(
            guest=request.user,
            room=room,
            check_in_date=ci_date,
            check_out_date=co_date,
            total_room_price=total_room_price,
            deposit_amount=deposit,
            status='PENDING'
        )
        
        # Add services
        for svc_id in selected_services:
            svc = Service.objects.get(id=svc_id)
            qty = 1 # simplified
            BookingService.objects.create(booking=booking, service=svc, quantity=qty)
            
        # Redirect to mock VNPay payment
        request.session['pending_booking_id'] = booking.id
        return redirect('payment_vnpay')
        
    return render(request, 'core/book_room.html', {'room': room, 'services': services})

@login_required
def payment_vnpay(request):
    booking_id = request.session.get('pending_booking_id')
    if not booking_id:
        return redirect('index')
        
    booking = get_object_or_404(Booking, id=booking_id)
    
    if request.method == 'POST':
        # Simulate successful payment
        Payment.objects.create(
            booking=booking,
            amount=booking.deposit_amount,
            payment_method='VNPAY',
            transaction_id='VNPDEMO123456'
        )
        booking.status = 'CONFIRMED'
        booking.save()
        
        # Send fake email notification (console backend)
        from django.core.mail import send_mail
        send_mail(
            'Xác nhận đặt phòng thành công',
            f'Chào {booking.guest.username},\n\nBạn đã đặt phòng {booking.room.code} thành công.\nCheck-in: {booking.check_in_date}\nCheck-out: {booking.check_out_date}\nTiền cọc: {booking.deposit_amount}',
            'noreply@homestay.com',
            [booking.guest.email or 'guest@example.com'],
            fail_silently=True,
        )
        
        messages.success(request, 'Thanh toán cọc thành công! Đặt phòng đã được xác nhận.')
        del request.session['pending_booking_id']
        return redirect('index')
        
    return render(request, 'core/payment_vnpay.html', {'booking': booking})

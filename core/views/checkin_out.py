from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from core.models import Booking, Room, Payment
from django.utils import timezone
import datetime

def is_staff(user):
    return user.is_staff

@login_required
@user_passes_test(is_staff)
def dashboard(request):
    # Lễ tân/Quản lý dashboard
    today = timezone.now().date()
    arrivals = Booking.objects.filter(check_in_date=today, status='CONFIRMED')
    departures = Booking.objects.filter(check_out_date=today, status='CHECKED_IN')
    cleaning_rooms = Room.objects.filter(status='CLEANING')
    
    return render(request, 'core/dashboard.html', {
        'arrivals': arrivals,
        'departures': departures,
        'cleaning_rooms': cleaning_rooms
    })

@login_required
@user_passes_test(is_staff)
def process_checkin(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    if booking.status == 'CONFIRMED':
        booking.status = 'CHECKED_IN'
        booking.save()
        
        room = booking.room
        room.status = 'OCCUPIED'
        room.save()
        
        messages.success(request, f'Check-in thành công cho phòng {room.code}.')
    return redirect('dashboard')

@login_required
@user_passes_test(is_staff)
def process_checkout(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    if booking.status == 'CHECKED_IN':
        # Calculate extra services
        services_cost = sum(bs.service.price * bs.quantity for bs in booking.services.all())
        total_cost = booking.total_room_price + services_cost
        remaining_balance = total_cost - booking.deposit_amount
        
        if request.method == 'POST':
            # Pay remaining
            Payment.objects.create(
                booking=booking,
                amount=remaining_balance,
                payment_method='CASH', # simplify
            )
            
            booking.status = 'CHECKED_OUT'
            booking.save()
            
            room = booking.room
            room.status = 'CLEANING'
            room.save()
            
            # Simulate notification to cleaning staff
            # (print statement removed to avoid cp1252 charmap encoding error in test runner)
            
            messages.success(request, f'Check-out thành công cho phòng {room.code}.')
            return redirect('dashboard')
            
        return render(request, 'core/checkout_summary.html', {
            'booking': booking,
            'services_cost': services_cost,
            'total_cost': total_cost,
            'deposit_amount': booking.deposit_amount,
            'remaining_balance': remaining_balance
        })
        
    return redirect('dashboard')

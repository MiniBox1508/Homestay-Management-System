from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from core.models import Booking, Payment
from django.utils import timezone
import datetime

@login_required
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, guest=request.user)
    
    if booking.status not in ['PENDING', 'CONFIRMED']:
        messages.error(request, 'Không thể huỷ đơn đặt phòng này.')
        return redirect('index')
        
    if request.method == 'POST':
        now = timezone.now().date()
        # Tính toán mốc 24h: Nếu ngày huỷ trước ngày check-in ít nhất 1 ngày (24h)
        delta = (booking.check_in_date - now).days
        
        if delta >= 1:
            # Hoàn 100% tiền cọc
            if booking.deposit_amount > 0:
                Payment.objects.create(
                    booking=booking,
                    amount=booking.deposit_amount,
                    payment_method='VNPAY',
                    is_refund=True
                )
                messages.success(request, 'Huỷ phòng thành công. Bạn sẽ được hoàn lại 100% tiền cọc.')
            else:
                messages.success(request, 'Huỷ phòng thành công.')
        else:
            # Dưới 24h: Mất cọc
            messages.warning(request, 'Huỷ phòng dưới 24h. Bạn sẽ không được hoàn lại tiền cọc.')
            
        booking.status = 'CANCELLED'
        booking.save()
        return redirect('index')
        
    return render(request, 'core/cancel_booking.html', {'booking': booking})

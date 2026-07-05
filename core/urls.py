from django.urls import path
from .views import booking, checkin_out, cancellation, guest_lookup

urlpatterns = [
    path('', booking.index, name='index'),
    path('book/<int:room_id>/', booking.book_room, name='book_room'),
    path('payment/vnpay/', booking.payment_vnpay, name='payment_vnpay'),
    
    path('dashboard/', checkin_out.dashboard, name='dashboard'),
    path('checkin/<int:booking_id>/', checkin_out.process_checkin, name='process_checkin'),
    path('checkout/<int:booking_id>/', checkin_out.process_checkout, name='process_checkout'),
    
    path('cancel/<int:booking_id>/', cancellation.cancel_booking, name='cancel_booking'),
    
    path('lookup/', guest_lookup.lookup, name='guest_lookup'),
]

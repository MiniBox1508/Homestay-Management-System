from django.test import TestCase, Client
from django.urls import reverse
from core.models import Guest, RoomType, Room, Service, Booking, BookingService, Payment
from django.utils import timezone
import datetime

class BackendLogicTests(TestCase):
    def setUp(self):
        self.guest = Guest.objects.create_user(username='testguest', password='password123', first_name='Test', last_name='Guest', phone_number='0123456789')
        self.staff = Guest.objects.create_user(username='staff', password='password123', is_staff=True)
        
        self.room_type = RoomType.objects.create(name='Standard Room', description='Nice room')
        self.room = Room.objects.create(code='101', room_type=self.room_type, capacity=2, price_per_night=500000)
        self.service = Service.objects.create(name='Thuê xe máy', price=150000, charge_type='PER_NIGHT')
        
        self.client = Client()

    def test_booking_creation_and_checkin(self):
        # Tạo đơn đặt phòng
        ci_date = timezone.now().date()
        co_date = ci_date + datetime.timedelta(days=2) # 2 nights
        
        total_price = self.room.price_per_night * 2 # 1,000,000
        deposit = float(total_price) * 0.3 # 300,000
        
        booking = Booking.objects.create(
            guest=self.guest,
            room=self.room,
            check_in_date=ci_date,
            check_out_date=co_date,
            total_room_price=total_price,
            deposit_amount=deposit,
            status='CONFIRMED'
        )
        BookingService.objects.create(booking=booking, service=self.service, quantity=2)
        
        self.assertEqual(booking.total_room_price, 1000000)
        self.assertEqual(booking.deposit_amount, 300000)
        
        # Test Check-in
        self.client.login(username='staff', password='password123')
        response = self.client.get(reverse('process_checkin', args=[booking.id]))
        
        booking.refresh_from_db()
        self.room.refresh_from_db()
        
        self.assertEqual(booking.status, 'CHECKED_IN')
        self.assertEqual(self.room.status, 'OCCUPIED')
        
    def test_checkout_calculation(self):
        # Giả lập booking đã check-in
        booking = Booking.objects.create(
            guest=self.guest,
            room=self.room,
            check_in_date=timezone.now().date(),
            check_out_date=timezone.now().date() + datetime.timedelta(days=1),
            total_room_price=500000,
            deposit_amount=150000,
            status='CHECKED_IN'
        )
        BookingService.objects.create(booking=booking, service=self.service, quantity=1) # 150000
        
        self.client.login(username='staff', password='password123')
        # Gửi POST để thực hiện check-out
        response = self.client.post(reverse('process_checkout', args=[booking.id]))
        
        booking.refresh_from_db()
        self.room.refresh_from_db()
        
        self.assertEqual(booking.status, 'CHECKED_OUT')
        self.assertEqual(self.room.status, 'CLEANING')
        
        # Kiểm tra giao dịch Payment cuối (Total = 500k + 150k - 150k = 500k)
        payment = Payment.objects.filter(booking=booking).last()
        self.assertIsNotNone(payment)
        self.assertEqual(payment.amount, 500000)
        
    def test_cancellation_above_24h(self):
        # Ngày nhận phòng là 2 ngày sau
        ci_date = timezone.now().date() + datetime.timedelta(days=2)
        booking = Booking.objects.create(
            guest=self.guest,
            room=self.room,
            check_in_date=ci_date,
            check_out_date=ci_date + datetime.timedelta(days=1),
            total_room_price=500000,
            deposit_amount=150000,
            status='CONFIRMED'
        )
        
        self.client.login(username='testguest', password='password123')
        response = self.client.post(reverse('cancel_booking', args=[booking.id]))
        
        booking.refresh_from_db()
        self.assertEqual(booking.status, 'CANCELLED')
        
        # Kiểm tra có tạo refund
        refund = Payment.objects.filter(booking=booking, is_refund=True).first()
        self.assertIsNotNone(refund)
        self.assertEqual(refund.amount, 150000)
        
    def test_cancellation_below_24h(self):
        # Ngày nhận phòng là hôm nay
        ci_date = timezone.now().date()
        booking = Booking.objects.create(
            guest=self.guest,
            room=self.room,
            check_in_date=ci_date,
            check_out_date=ci_date + datetime.timedelta(days=1),
            total_room_price=500000,
            deposit_amount=150000,
            status='CONFIRMED'
        )
        
        self.client.login(username='testguest', password='password123')
        response = self.client.post(reverse('cancel_booking', args=[booking.id]))
        
        booking.refresh_from_db()
        self.assertEqual(booking.status, 'CANCELLED')
        
        # Kiểm tra không tạo refund
        refund = Payment.objects.filter(booking=booking, is_refund=True).first()
        self.assertIsNone(refund)
        
    def test_guest_lookup_logic(self):
        self.client.login(username='staff', password='password123')
        response = self.client.get(reverse('guest_lookup') + '?q=0123456789')
        self.assertIn(self.guest, response.context['guests'])
        
        response2 = self.client.get(reverse('guest_lookup') + '?q=nonexistent')
        self.assertNotIn(self.guest, response2.context['guests'])


class FrontendUITests(TestCase):
    def setUp(self):
        self.guest = Guest.objects.create_user(username='testguest', password='password123')
        self.staff = Guest.objects.create_user(username='staff', password='password123', is_staff=True)
        self.room_type = RoomType.objects.create(name='Standard Room')
        self.room = Room.objects.create(code='101', room_type=self.room_type, capacity=2, price_per_night=500000)
        self.client = Client()

    def test_index_page_ui(self):
        response = self.client.get(reverse('index'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'core/index.html')
        self.assertContains(response, 'Phòng đang trống')
        self.assertContains(response, '101') # Mã phòng

    def test_book_room_page_ui(self):
        self.client.login(username='testguest', password='password123')
        response = self.client.get(reverse('book_room', args=[self.room.id]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'core/book_room.html')
        self.assertContains(response, 'Đặt phòng 101')
        self.assertContains(response, '<input type="date" name="check_in"')
        self.assertContains(response, '<input type="date" name="check_out"')

    def test_dashboard_ui_permissions(self):
        # User thường bị redirect
        self.client.login(username='testguest', password='password123')
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 302) # redirect to login (by default for user_passes_test)
        
        # Staff vào được
        self.client.login(username='staff', password='password123')
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'core/dashboard.html')
        self.assertContains(response, 'Check-in Hôm Nay')
        self.assertContains(response, 'Phòng cần dọn dẹp')
        
    def test_checkout_summary_ui(self):
        booking = Booking.objects.create(
            guest=self.guest,
            room=self.room,
            check_in_date=timezone.now().date(),
            check_out_date=timezone.now().date() + datetime.timedelta(days=1),
            total_room_price=500000,
            deposit_amount=100000,
            status='CHECKED_IN'
        )
        self.client.login(username='staff', password='password123')
        response = self.client.get(reverse('process_checkout', args=[booking.id]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'core/checkout_summary.html')
        self.assertContains(response, '500000') # Tiền phòng
        self.assertContains(response, '100000') # Đặt cọc
        self.assertContains(response, 'Xác nhận thanh toán & Trả phòng')

from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone

class Guest(AbstractUser):
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}" or self.username

class RoomType(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

class Room(models.Model):
    STATUS_CHOICES = (
        ('READY', 'Sẵn sàng'),
        ('OCCUPIED', 'Đang sử dụng'),
        ('CLEANING', 'Cần dọn dẹp'),
    )
    code = models.CharField(max_length=10, unique=True)
    room_type = models.ForeignKey(RoomType, on_delete=models.CASCADE)
    capacity = models.IntegerField(default=2)
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='READY')

    def __str__(self):
        return f"{self.code} - {self.room_type.name}"

class Service(models.Model):
    CHARGE_TYPES = (
        ('PER_PERSON', 'Tính theo người'),
        ('PER_NIGHT', 'Tính theo đêm'),
        ('ONCE', 'Tính một lần'),
    )
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    charge_type = models.CharField(max_length=20, choices=CHARGE_TYPES, default='ONCE')

    def __str__(self):
        return self.name

class Booking(models.Model):
    STATUS_CHOICES = (
        ('PENDING', 'Chờ thanh toán cọc'),
        ('CONFIRMED', 'Đã xác nhận'),
        ('CHECKED_IN', 'Đã nhận phòng'),
        ('CHECKED_OUT', 'Đã trả phòng'),
        ('CANCELLED', 'Đã hủy'),
    )
    guest = models.ForeignKey(Guest, on_delete=models.CASCADE, related_name='bookings')
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='bookings')
    check_in_date = models.DateField()
    check_out_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    total_room_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    deposit_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Booking #{self.id} - {self.guest.username}"

class BookingService(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name='services')
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.service.name} x {self.quantity} for Booking #{self.booking.id}"

class Payment(models.Model):
    METHOD_CHOICES = (
        ('VNPAY', 'VNPay'),
        ('CASH', 'Tiền mặt'),
        ('CREDIT_CARD', 'Thẻ tín dụng'),
    )
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateTimeField(auto_now_add=True)
    payment_method = models.CharField(max_length=20, choices=METHOD_CHOICES, default='VNPAY')
    transaction_id = models.CharField(max_length=100, blank=True, null=True)
    is_refund = models.BooleanField(default=False)

    def __str__(self):
        return f"Payment {self.id} for Booking #{self.booking.id}"

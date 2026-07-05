from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Guest, RoomType, Room, Service, Booking, BookingService, Payment

class GuestAdmin(UserAdmin):
    model = Guest
    list_display = ['username', 'email', 'first_name', 'last_name', 'phone_number', 'is_staff']
    fieldsets = UserAdmin.fieldsets + (
        ('Extra Info', {'fields': ('phone_number', 'address')}),
    )

admin.site.register(Guest, GuestAdmin)
admin.site.register(RoomType)
admin.site.register(Room)
admin.site.register(Service)

class BookingServiceInline(admin.TabularInline):
    model = BookingService
    extra = 1

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'guest', 'room', 'check_in_date', 'check_out_date', 'status')
    inlines = [BookingServiceInline]

admin.site.register(Payment)

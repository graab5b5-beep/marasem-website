from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, WeddingService

# تخصيص عرض المستخدمين في لوحة التحكم
class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ['phone_number', 'username', 'user_type', 'is_staff']
    fieldsets = UserAdmin.fieldsets + (
        ('معلومات مراسم الإضافية', {'fields': ('phone_number', 'user_type')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('معلومات مراسم الإضافية', {'fields': ('phone_number', 'user_type')}),
    )

# تخصيص عرض الخدمات (قاعات، مطابخ، استوديوهات)
@admin.register(WeddingService)
class WeddingServiceAdmin(admin.ModelAdmin):
    list_display = ['title', 'service_type', 'price', 'city', 'provider']
    list_filter = ['service_type', 'city']
    search_fields = ['title', 'city']
from .models import Booking

# تسجيل موديل الحجوزات لتظهر في لوحة التحكم
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['client', 'service', 'booking_date', 'status']
    list_filter = ['status', 'booking_date']
    search_fields = ['client__phone_number', 'service__title']

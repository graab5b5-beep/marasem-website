from django.db import models
from django.contrib.auth.models import AbstractUser

# 1️⃣ تعديل موديل المستخدم ليدعم رقم الهاتف كمعرف أساسي ونوع الحساب
class CustomUser(AbstractUser):
    USER_TYPE_CHOICES = (
        ('client', 'عميل / صاحب مناسبة'),
        ('provider', 'مزود خدمة (قاعة، مطبخ، استوديو)'),
    )
    phone_number = models.CharField(max_length=15, unique=True, verbose_name="رقم الهاتف")
    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES, default='client', verbose_name="نوع الحساب")

    # تعيين رقم الهاتف لتسجيل الدخول بدلاً من اسم المستخدم المعتاد
    USERNAME_FIELD = 'phone_number'
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return f"{self.first_name} - {self.phone_number}"

# 2️⃣ موديل الخدمات (صالة، مطبخ، تصوير، إلخ)
class WeddingService(models.Model):
    SERVICE_TYPE_CHOICES = (
        ('hall', 'صالة / قاعة أفراح'),
        ('catering', 'مطبخ / خدمات تغذية'),
        ('studio', 'استوديو تصوير وإنتاج'),
    )
    
    provider = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='services', verbose_name="مزود الخدمة")
    title = models.CharField(max_length=200, verbose_name="اسم القاعة أو الخدمة")
    service_type = models.CharField(max_length=10, choices=SERVICE_TYPE_CHOICES, verbose_name="نوع الخدمة")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="السعر (ريال يمني)")
    city = models.CharField(max_length=100, default="صنعاء", verbose_name="المحافظة / المدينة")
    location_details = models.TextField(verbose_name="تفاصيل الموقع الجغرافي / العنوان بدقة")
    latitude = models.FloatField(blank=True, null=True, verbose_name="خط العرض للخريطة")
    longitude = models.FloatField(blank=True, null=True, verbose_name="خط الطول للخريطة")
    description = models.TextField(blank=True, verbose_name="وصف الخدمة ومميزاتها")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.get_service_type_display()}) - {self.price} ريال"
# 3️⃣ موديل الحجوزات الذكي لمنع تضارب التواريخ
class Booking(models.Model):
    STATUS_CHOICES = (
        ('pending', 'قيد الانتظار / مراجعة المزود'),
        ('confirmed', 'مؤكد ومحجوز'),
        ('cancelled', 'ملغي'),
    )

    client = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='my_bookings', verbose_name="العميل")
    service = models.ForeignKey(WeddingService, on_delete=models.CASCADE, related_name='bookings', verbose_name="الخدمة (قاعة/مطبخ/استوديو)")
    booking_date = models.DateField(verbose_name="تاريخ المناسبة")
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='pending', verbose_name="حالة الحجز")
    notes = models.TextField(blank=True, null=True, verbose_name="ملاحظات أو طلبات خاصة من العميل")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # منع حجز نفس الخدمة في نفس التاريخ مرتين
        unique_together = ('service', 'booking_date')
        verbose_name = "حجز"
        verbose_name_plural = "الحجوزات"

    def __str__(self):
        return f"حجز {self.service.title} بتاريخ {self.booking_date} - ({self.get_status_display()})"


 
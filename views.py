from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, login as auth_login
from .forms import CustomUserCreationForm
from .models import WeddingService, Booking

# 1️⃣ دالة تسجيل حساب جديد
def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # تسجيل الدخول تلقائياً بعد التسجيل
            return redirect('home')
    else:
        form = CustomUserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})

# 2️⃣ دالة تسجيل الدخول برقم الهاتف
def login_view(request):
    error_message = None
    if request.method == 'POST':
        phone = request.POST.get('phone_number')
        password = request.POST.get('password')
        user = authenticate(request, username=phone, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('home')
        else:
            error_message = "رقم الهاتف أو كلمة المرور غير صحيحة"
    return render(request, 'accounts/login.html', {'error': error_message})

# 3️⃣ دالة الصفحة الرئيسية للموقع (منصة مراسم)
def home_view(request):
    return render(request, 'accounts/index.html')

# 4️⃣ دالة لوحة التحكم المحدثة (Dashboard)
# تجلب الخدمات للحاسبة الذكية، وتستدعي حجوزات المستخدم الفعلية من قاعدة البيانات
def dashboard_view(request):
    if not request.user.is_authenticated:
        return redirect('login')
        
    # جلب الخدمات ديناميكياً من قاعدة البيانات (الـ Models) ليتم حسابها تلقائياً
    halls = WeddingService.objects.filter(service_type='hall')
    studios = WeddingService.objects.filter(service_type='studio')
    catering = WeddingService.objects.filter(service_type='catering')
    
    # جلب الحجوزات الخاصة بهذا المستخدم الحالية وتعدادها من جدول الـ Booking لمنع التضارب
    user_bookings = Booking.objects.filter(client=request.user).order_by('-booking_date')
    total_bookings = user_bookings.count()
    
    context = {
        'user_type': getattr(request.user, 'user_type', 'client'),
        'halls': halls,
        'studios': studios,
        'catering': catering,
        'user_bookings': user_bookings,
        'total_bookings': total_bookings,
    }
    return render(request, 'accounts/dashboard.html', context)
# دالة عرض تفاصيل الخدمة، حجز التاريخ، وتوليد الدعوة المؤقتة
def service_detail_view(request, service_id):
    try:
        service = WeddingService.objects.get(id=service_id)
    except WeddingService.DoesNotExist:
        return redirect('home')

    # التحقق مما إذا كان هناك حجز مؤكد أو معلق في نفس التاريخ لمنع التضارب
    already_booked_dates = Booking.objects.filter(service=service).values_list('booking_date', flat=True)
    # تحويل التواريخ لنصوص لسهولة قراءتها في الجافاسكريبت
    booked_dates_list = [date.strftime('%Y-%m-%d') for date in already_booked_dates]

    context = {
        'service': service,
        'booked_dates': booked_dates_list,
    }
    return render(request, 'accounts/service_detail.html', context)






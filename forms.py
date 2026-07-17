from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import User

# نموذج إنشاء حساب جديد متوافق مع رقم الهاتف
class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('phone_number', 'username', 'is_client', 'is_vendor')

# نموذج تعديل بيانات المستخدم
class CustomUserChangeForm(UserChangeForm):
    class Meta:
        model = User
        fields = ('phone_number', 'username', 'is_client', 'is_vendor')

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from .models import User
@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    model = User
    list_display = ('id','email','name','phone','is_staff','is_active')
    ordering = ('email',)
    search_fields = ('email','name','phone')

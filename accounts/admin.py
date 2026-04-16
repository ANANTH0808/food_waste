from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'role', 'phone', 'organization_name', 'is_active', 'date_joined')
    list_filter = ('role', 'is_active', 'is_staff')
    search_fields = ('username', 'email', 'phone', 'organization_name')
    ordering = ('-date_joined',)

    fieldsets = UserAdmin.fieldsets + (
        ('Platform Info', {'fields': ('role', 'phone', 'address', 'organization_name')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Platform Info', {'fields': ('role', 'phone', 'address', 'organization_name')}),
    )

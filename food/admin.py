from django.contrib import admin
from .models import Food


@admin.register(Food)
class FoodAdmin(admin.ModelAdmin):
    list_display = ('food_name', 'donor', 'food_type', 'quantity', 'status', 'expiry_time', 'created_at')
    list_filter = ('status', 'food_type')
    search_fields = ('food_name', 'donor__username', 'pickup_location')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')

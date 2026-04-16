from django.contrib import admin
from .models import FoodRequest


@admin.register(FoodRequest)
class FoodRequestAdmin(admin.ModelAdmin):
    list_display = ('food', 'ngo', 'status', 'requested_at', 'updated_at')
    list_filter = ('status',)
    search_fields = ('food__food_name', 'ngo__username')
    readonly_fields = ('requested_at', 'updated_at')

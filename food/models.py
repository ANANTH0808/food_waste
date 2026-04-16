from django.db import models
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.utils import timezone

User = get_user_model()


class Food(models.Model):

    FOOD_TYPE_CHOICES = (
        ('veg', 'Vegetarian'),
        ('non-veg', 'Non-Vegetarian'),
    )

    STATUS_CHOICES = (
        ('available', 'Available'),
        ('requested', 'Requested'),
        ('donated', 'Donated'),
    )

    donor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='food_listings')
    food_name = models.CharField(max_length=100, verbose_name='Food Name')
    description = models.TextField(blank=True, verbose_name='Additional Notes')
    quantity = models.PositiveIntegerField(help_text='Number of servings / portions')
    food_type = models.CharField(max_length=10, choices=FOOD_TYPE_CHOICES, verbose_name='Food Type')
    prepared_time = models.DateTimeField(verbose_name='Prepared At')
    expiry_time = models.DateTimeField(verbose_name='Best Before')
    pickup_location = models.TextField(verbose_name='Pickup Address')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Food Listing'
        verbose_name_plural = 'Food Listings'

    def __str__(self):
        return f"{self.food_name} by {self.donor.username}"

    def clean(self):
        if self.expiry_time and self.prepared_time:
            if self.expiry_time <= self.prepared_time:
                raise ValidationError("Expiry time must be after the prepared time.")

    def is_expired(self):
        return self.expiry_time < timezone.now()

    def is_available(self):
        return self.status == 'available' and not self.is_expired()

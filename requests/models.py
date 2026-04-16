from django.db import models
from django.contrib.auth import get_user_model
from food.models import Food

User = get_user_model()


class FoodRequest(models.Model):

    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    )

    food = models.ForeignKey(Food, on_delete=models.CASCADE, related_name='requests')
    ngo = models.ForeignKey(User, on_delete=models.CASCADE, related_name='food_requests')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    note = models.TextField(blank=True, verbose_name='Pickup Note', help_text='Any details for the donor about pickup.')
    requested_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-requested_at']
        verbose_name = 'Food Request'
        verbose_name_plural = 'Food Requests'

    def __str__(self):
        return f"{self.food.food_name} → {self.ngo.username} ({self.status})"

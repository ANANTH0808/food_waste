from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import RegexValidator


phone_validator = RegexValidator(
    regex=r'^\+?1?\d{9,15}$',
    message="Enter a valid phone number (9-15 digits, optionally starting with +)."
)


class User(AbstractUser):

    ROLE_CHOICES = (
        ('donor', 'Donor'),
        ('ngo', 'NGO'),
    )

    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    phone = models.CharField(max_length=15, validators=[phone_validator])
    address = models.TextField()
    organization_name = models.CharField(
        max_length=150,
        blank=True,
        verbose_name='Organization / NGO Name',
        help_text='Required for NGO accounts.'
    )

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"

    def is_donor(self):
        return self.role == 'donor'

    def is_ngo(self):
        return self.role == 'ngo'

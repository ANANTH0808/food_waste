from django import forms
from django.utils import timezone
from .models import Food


class FoodForm(forms.ModelForm):
    class Meta:
        model = Food
        fields = ['food_name', 'description', 'quantity', 'food_type', 'prepared_time', 'expiry_time', 'pickup_location']
        widgets = {
            'food_name': forms.TextInput(attrs={'placeholder': 'e.g. Biryani, Roti, Salad'}),
            'description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Any allergens, packaging details, or special notes...'}),
            'quantity': forms.NumberInput(attrs={'placeholder': 'Number of servings', 'min': 1}),
            'food_type': forms.Select(),
            'prepared_time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'expiry_time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'pickup_location': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Full pickup address...'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.Select):
                field.widget.attrs['class'] = 'form-select'
            else:
                field.widget.attrs['class'] = 'form-control'

    def clean(self):
        cleaned = super().clean()
        prepared = cleaned.get('prepared_time')
        expiry = cleaned.get('expiry_time')
        if prepared and expiry:
            if expiry <= prepared:
                self.add_error('expiry_time', 'Expiry time must be after the prepared time.')
        return cleaned

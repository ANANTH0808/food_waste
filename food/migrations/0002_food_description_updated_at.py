import django.utils.timezone
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('food', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='food',
            name='description',
            field=models.TextField(blank=True, verbose_name='Additional Notes'),
        ),
        migrations.AddField(
            model_name='food',
            name='updated_at',
            field=models.DateTimeField(auto_now=True),
        ),
        migrations.AlterField(
            model_name='food',
            name='food_type',
            field=models.CharField(
                choices=[('veg', 'Vegetarian'), ('non-veg', 'Non-Vegetarian')],
                max_length=10,
                verbose_name='Food Type'
            ),
        ),
    ]

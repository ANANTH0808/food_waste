from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('requests', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='foodrequest',
            name='note',
            field=models.TextField(
                blank=True,
                verbose_name='Pickup Note',
                help_text='Any details for the donor about pickup.'
            ),
        ),
        migrations.AddField(
            model_name='foodrequest',
            name='updated_at',
            field=models.DateTimeField(auto_now=True),
        ),
    ]

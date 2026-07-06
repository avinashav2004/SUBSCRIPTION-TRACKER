from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('tracker', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='subscription',
            name='reminder_sent_for_renewal',
            field=models.DateField(blank=True, null=True),
        ),
    ]

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True
    dependencies = [("orders", "0001_initial")]
    operations = [
        migrations.CreateModel(
            name="Payment",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("provider", models.CharField(choices=[("razorpay", "Razorpay"), ("stripe", "Stripe"), ("cod", "Cash on Delivery")], max_length=20)),
                ("provider_order_id", models.CharField(blank=True, max_length=120)),
                ("provider_payment_id", models.CharField(blank=True, max_length=120)),
                ("status", models.CharField(default="created", max_length=30)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("order", models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name="payment", to="orders.order")),
            ],
        )
    ]

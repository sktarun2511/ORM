from decimal import Decimal

from django.db import migrations


def add_initial_orders(apps, schema_editor):
    FoodOrder = apps.get_model("foodapp", "FoodOrder")
    orders = (
        ("Arun", "Dosa", 2, Decimal("40.00")),
        ("Priya", "Idli", 4, Decimal("25.00")),
        ("Ravi", "Chicken Biryani", 1, Decimal("180.00")),
        ("Meena", "Meals", 3, Decimal("90.00")),
        ("Karthik", "Pongal", 2, Decimal("45.00")),
    )
    for customer_name, food_name, quantity, price in orders:
        FoodOrder.objects.get_or_create(
            customer_name=customer_name,
            food_name=food_name,
            defaults={
                "quantity": quantity,
                "price": price,
            },
        )


def remove_initial_orders(apps, schema_editor):
    FoodOrder = apps.get_model("foodapp", "FoodOrder")
    keys = (
        ("Arun", "Dosa"),
        ("Priya", "Idli"),
        ("Ravi", "Chicken Biryani"),
        ("Meena", "Meals"),
        ("Karthik", "Pongal"),
    )
    for customer_name, food_name in keys:
        FoodOrder.objects.filter(
            customer_name=customer_name,
            food_name=food_name,
        ).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("foodapp", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(add_initial_orders, remove_initial_orders),
    ]

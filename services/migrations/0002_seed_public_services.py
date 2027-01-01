from django.db import migrations


def add_services(apps, schema_editor):
    Service = apps.get_model("services", "Service")
    entries = [
        ("Smooth Shave", "Enjoy a smooth and refreshing shaving experience with expert care and precision. Get a clean, polished look while keeping your skin comfortable and refreshed.", 30, "100.00"),
        ("Beard Trimming", "Get the perfect beard shape with professional trimming and precise detailing. Keep your beard neat, stylish, and well-groomed with our expert care.", 30, "150.00"),
        ("Haircut Styles", "Discover the perfect haircut that matches your personality and style. Our skilled professionals deliver precision cuts and modern hairstyles to give you a fresh, confident look.", 45, "200.00"),
    ]
    for name, description, duration, price in entries:
        Service.objects.get_or_create(name=name, defaults={"description": description, "duration_minutes": duration, "price": price, "is_active": True})


def remove_services(apps, schema_editor):
    Service = apps.get_model("services", "Service")
    Service.objects.filter(name__in=["Smooth Shave", "Beard Trimming", "Haircut Styles"]).delete()


class Migration(migrations.Migration):
    dependencies = [("services", "0001_initial")]
    operations = [migrations.RunPython(add_services, remove_services)]

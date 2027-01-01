from django.db import migrations


def add_staff(apps, schema_editor):
    StaffMember = apps.get_model("staff", "StaffMember")
    entries = [
        ("Jhon Smith", "Junior Barber", "Dedicated to precision haircuts and attentive grooming care.", "img/team/1.png"),
        ("Jems Smith", "Junior Barber", "Focused on stylish cuts, beard trims and a comfortable salon visit.", "img/team/2.png"),
        ("Thomas J Watson", "Junior Barber", "Helping clients find a polished look with professional care.", "img/team/3.png"),
    ]
    for name, role, bio, photo in entries:
        StaffMember.objects.get_or_create(name=name, defaults={"role": role, "bio": bio, "photo": photo, "is_active": True})


def remove_staff(apps, schema_editor):
    StaffMember = apps.get_model("staff", "StaffMember")
    StaffMember.objects.filter(name__in=["Jhon Smith", "Jems Smith", "Thomas J Watson"]).delete()


class Migration(migrations.Migration):
    dependencies = [("staff", "0002_staffmember_photo")]
    operations = [migrations.RunPython(add_staff, remove_staff)]

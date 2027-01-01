from django.contrib import admin
from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("starts_at", "contact_name", "contact_email", "service", "staff_member", "status")
    list_filter = ("status", "starts_at", "service")
    search_fields = ("contact_name", "contact_email", "contact_phone", "service__name", "staff_member__name")
    autocomplete_fields = ("customer", "service", "staff_member")

from django.contrib import admin
from .models import StaffMember


@admin.register(StaffMember)
class StaffMemberAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "is_active")
    list_filter = ("is_active", "role")
    search_fields = ("name", "role")

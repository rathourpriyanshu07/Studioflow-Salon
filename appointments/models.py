from django.db import models


class Appointment(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        CONFIRMED = "confirmed", "Confirmed"
        COMPLETED = "completed", "Completed"
        CANCELLED = "cancelled", "Cancelled"

    customer = models.ForeignKey("customers.Customer", on_delete=models.CASCADE, null=True, blank=True, related_name="appointments")
    contact_name = models.CharField(max_length=120, default="")
    contact_email = models.EmailField(default="")
    contact_phone = models.CharField(max_length=30, blank=True)
    service = models.ForeignKey("services.Service", on_delete=models.PROTECT, related_name="appointments")
    staff_member = models.ForeignKey("staff.StaffMember", on_delete=models.SET_NULL, null=True, blank=True, related_name="appointments")
    starts_at = models.DateTimeField()
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=12, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["starts_at"]

    def __str__(self):
        return f"{self.service} for {self.contact_name} at {self.starts_at:%Y-%m-%d %H:%M}"

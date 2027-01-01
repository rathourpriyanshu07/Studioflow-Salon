from django.db import models


class StaffMember(models.Model):
    name = models.CharField(max_length=120)
    role = models.CharField(max_length=120)
    bio = models.TextField(blank=True)
    photo = models.CharField(max_length=255, blank=True, help_text="Path under static/, for example img/team/1.png")
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "staff member"
        verbose_name_plural = "staff members"

    def __str__(self):
        return f"{self.name} — {self.role}"

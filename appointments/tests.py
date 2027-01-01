from datetime import timedelta
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from services.models import Service
from .models import Appointment


class AppointmentRequestTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.service = Service.objects.create(
            name="Test haircut", description="Test service", duration_minutes=30, price="25.00", is_active=True,
        )

    def future_datetime(self):
        return timezone.localtime(timezone.now() + timedelta(days=2)).strftime("%Y-%m-%dT%H:%M")

    def test_guest_can_open_appointment_request(self):
        response = self.client.get(reverse("appointments:create"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Request an appointment")
        self.assertContains(response, "breadcam_bg")

    def test_request_rejects_invalid_email_and_past_time(self):
        response = self.client.post(reverse("appointments:create"), {
            "contact_name": "Visitor", "contact_email": "bad-email", "contact_phone": "",
            "service": self.service.pk, "staff_member": "", "starts_at": "2020-01-01T10:00", "notes": "",
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Enter a valid email address")
        self.assertEqual(Appointment.objects.count(), 0)

    def test_past_appointment_time_is_rejected(self):
        response = self.client.post(reverse("appointments:create"), {
            "contact_name": "Visitor", "contact_email": "visitor@example.com", "contact_phone": "",
            "service": self.service.pk, "staff_member": "", "starts_at": "2020-01-01T10:00", "notes": "",
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Choose a date and time in the future")
        self.assertEqual(Appointment.objects.count(), 0)

    def test_guest_can_submit_valid_request(self):
        response = self.client.post(reverse("appointments:create"), {
            "contact_name": "Visitor", "contact_email": "visitor@example.com", "contact_phone": "12345",
            "service": self.service.pk, "staff_member": "", "starts_at": self.future_datetime(), "notes": "Please confirm",
        })
        self.assertRedirects(response, reverse("appointments:received"))
        appointment = Appointment.objects.get()
        self.assertIsNone(appointment.customer_id)
        self.assertEqual(appointment.status, Appointment.Status.PENDING)
        self.assertEqual(appointment.contact_email, "visitor@example.com")
        received = self.client.get(reverse("appointments:received"))
        self.assertEqual(received.status_code, 200)
        self.assertContains(received, "breadcam_bg")
        self.assertContains(received, "Your appointment request has been received")

    def test_appointment_history_requires_login(self):
        response = self.client.get(reverse("appointments:list"))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('appointments:list')}")

    def test_customer_area_requires_login(self):
        response = self.client.get(reverse("customers:profile"))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('customers:profile')}")

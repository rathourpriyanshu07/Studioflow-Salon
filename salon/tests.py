from django.contrib.auth import get_user_model
from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse
from .models import ContactMessage


@override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
class PublicWebsiteTests(TestCase):
    def test_public_pages_keep_original_design_and_use_shared_layout(self):
        pages = ["home", "about", "service", "staff", "contact"]
        for page_name in pages:
            with self.subTest(page=page_name):
                response = self.client.get(reverse(page_name))
                self.assertEqual(response.status_code, 200)
                self.assertContains(response, "<header", html=False)
                self.assertContains(response, "StudioFlow")
                self.assertContains(response, 'name="viewport"', html=False)
                self.assertContains(response, "/static/css/style.css")
        home = self.client.get(reverse("home"))
        self.assertContains(home, "slider_active")
        self.assertContains(home, ".slider_area,.bradcam_area")

    def test_shared_footer_has_contact_details_and_working_page_links(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, "studioflow@gmail.com")
        self.assertContains(response, "Ahmedabad, Gujarat, India")
        self.assertContains(response, reverse("about"))
        self.assertContains(response, reverse("service"))
        self.assertContains(response, reverse("appointments:create"))
    def test_information_pages_have_no_duplicate_contact_appointment_section(self):
        for page_name in ("service", "staff", "about"):
            with self.subTest(page=page_name):
                response = self.client.get(reverse(page_name))
                self.assertEqual(response.status_code, 200)
                self.assertNotContains(response, "Make an Appointment")
                self.assertNotContains(response, "Visit our studio at")
                self.assertContains(response, 'href="/appointments/new/"')
    def test_service_page_hides_service_details_button(self):
        response = self.client.get(reverse("service"))
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, "View service details")
    def test_login_page_links_to_django_admin_login(self):
        response = self.client.get(reverse("login"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, reverse("admin:login"))
        self.assertContains(response, "Admin Login")
        self.assertContains(response, "admin-login-button")
    def test_guest_navigation_offers_login_and_registration(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, reverse("login"))
        self.assertContains(response, reverse("register"))

    def test_signed_in_navigation_offers_appointments_and_logout(self):
        user = get_user_model().objects.create_user(username="nav-user", password="safe-test-password")
        self.client.force_login(user)
        response = self.client.get(reverse("home"))
        self.assertContains(response, reverse("appointments:list"))
        self.assertContains(response, reverse("accounts:logout"))
        self.assertContains(response, "account-logout-btn")
        self.assertContains(response, reverse("customers:profile"))
        self.assertNotContains(response, reverse("login"))
        self.assertNotContains(response, reverse("register"))
        logout_response = self.client.post(reverse("accounts:logout"))
        self.assertRedirects(logout_response, reverse("home"))

    def test_contact_rejects_invalid_email(self):
        response = self.client.post(reverse("contact"), {
            "name": "Visitor", "email": "not-an-email", "subject": "Question", "message": "Hello",
        })
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, 'value="None"')
        self.assertContains(response, "Enter a valid email address")
        self.assertEqual(len(mail.outbox), 0)
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_contact_sends_valid_message(self):
        response = self.client.post(reverse("contact"), {
            "name": "Visitor", "email": "visitor@example.com", "subject": "Question", "message": "Hello StudioFlow",
        })
        self.assertRedirects(response, reverse("contact"))
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].reply_to, ["visitor@example.com"])
        saved_message = ContactMessage.objects.get(email="visitor@example.com")
        self.assertEqual(saved_message.subject, "Question")
        self.assertEqual(saved_message.message, "Hello StudioFlow")

    def test_service_and_staff_details_are_reachable(self):
        services = self.client.get(reverse("services:list"))
        self.assertEqual(services.status_code, 200)
        service = services.context["services"].first()
        self.assertIsNotNone(service)
        self.assertEqual(self.client.get(reverse("services:detail", args=[service.pk])).status_code, 200)
        members = self.client.get(reverse("staff:list"))
        member = members.context["members"].first()
        self.assertIsNotNone(member)
        self.assertEqual(self.client.get(reverse("staff:detail", args=[member.pk])).status_code, 200)

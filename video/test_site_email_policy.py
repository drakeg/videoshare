from django.contrib.auth import get_user_model
from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import SiteBranding, SiteEmailPolicy
from .services.pilot_users import send_pilot_user_setup_email
from .services.effective_preflight import EffectiveSettings


@override_settings(PILOT_USER_SETUP_EMAIL_ENABLED=False, EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
class SiteEmailPolicyTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.owner = User.objects.create_superuser("owner", password="test-password")
        self.staff = User.objects.create_user("staff", is_staff=True)
        self.viewer = User.objects.create_user("viewer", email="viewer@example.test")
        self.url = reverse("site_admin_email_policy")

    def test_staff_cannot_change_policy(self):
        self.client.force_login(self.staff)
        self.assertEqual(self.client.post(self.url, {"enabled": "on", "confirm": "on"}).status_code, 302)
        self.assertFalse(SiteEmailPolicy.objects.exists())

    def test_owner_can_enable_and_disable_delivery(self):
        self.client.force_login(self.owner)
        self.assertRedirects(self.client.post(self.url, {"enabled": "on", "confirm": "on"}), self.url)
        self.assertTrue(EffectiveSettings().PILOT_USER_SETUP_EMAIL_ENABLED)
        self.assertEqual(len(mail.outbox), 0)
        self.assertContains(self.client.get(reverse("site_admin_pilot_users")), "Email reset link")
        SiteBranding.objects.create(site_name="Acme Portal", tagline="Learn", headline="Training", subtitle="Videos")
        self.assertEqual(send_pilot_user_setup_email(user=self.viewer, setup_url="https://example.test/reset/"), "sent")
        self.assertEqual(mail.outbox[0].subject, "Set up your Acme Portal account")
        self.assertRedirects(self.client.post(self.url, {"confirm": "on"}), self.url)
        self.assertEqual(send_pilot_user_setup_email(user=self.viewer, setup_url="https://example.test/reset/"), "disabled")
        self.assertEqual(len(mail.outbox), 1)

    def test_confirmation_required(self):
        self.client.force_login(self.owner)
        self.assertEqual(self.client.post(self.url, {"enabled": "on"}).status_code, 400)
        self.assertFalse(SiteEmailPolicy.objects.exists())

from django.contrib.auth import get_user_model
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import SiteAccessPolicy


@override_settings(PRIVATE_PORTAL=False, ALLOW_PUBLIC_REGISTRATION=True)
class SiteAccessPolicyTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.owner = User.objects.create_superuser("owner", password="test-password")
        self.staff = User.objects.create_user("staff", password="test-password", is_staff=True)
        self.url = reverse("site_admin_access_policy")

    def test_staff_cannot_change_site_access(self):
        self.client.force_login(self.staff)
        self.assertEqual(self.client.post(self.url, {"private_portal": "on", "confirm": "on"}).status_code, 302)
        self.assertFalse(SiteAccessPolicy.objects.exists())

    def test_private_policy_applies_immediately_and_preserves_sign_in(self):
        self.client.force_login(self.owner)
        self.assertRedirects(self.client.post(self.url, {"private_portal": "on", "confirm": "on"}), self.url)
        self.assertEqual(self.client.get(reverse("video_list")).status_code, 200)
        self.client.logout()
        self.assertEqual(self.client.get(reverse("video_list")).status_code, 302)
        self.assertEqual(self.client.get(reverse("register")).status_code, 403)
        self.assertEqual(self.client.get(reverse("login")).status_code, 200)
        self.assertEqual(self.client.get(reverse("password_reset")).status_code, 200)

    def test_confirmation_and_private_registration_validation(self):
        self.client.force_login(self.owner)
        self.assertEqual(self.client.post(self.url, {"private_portal": "on"}).status_code, 400)
        self.assertEqual(self.client.post(self.url, {"private_portal": "on", "allow_public_registration": "on", "confirm": "on"}).status_code, 400)
        self.assertFalse(SiteAccessPolicy.objects.exists())

    def test_public_policy_can_be_restored_in_browser(self):
        SiteAccessPolicy.objects.create(private_portal=True, allow_public_registration=False)
        self.client.force_login(self.owner)
        self.assertRedirects(self.client.post(self.url, {"allow_public_registration": "on", "confirm": "on"}), self.url)
        self.client.logout()
        self.assertEqual(self.client.get(reverse("video_list")).status_code, 200)
        self.assertEqual(self.client.get(reverse("register")).status_code, 200)

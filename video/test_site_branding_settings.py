from io import BytesIO

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image

from .models import SiteBranding


class SiteBrandingSettingsTests(TestCase):
    def setUp(self):
        self.staff = get_user_model().objects.create_user(username="branding-staff", is_staff=True, password="test-password")
        self.user = get_user_model().objects.create_user(username="branding-viewer", password="test-password")
        self.url = reverse("site_admin_branding")
        self.data = {"site_name": "Acme Portal", "tagline": "Learn together", "headline": "Training library", "subtitle": "Watch and learn."}

    def test_ordinary_user_cannot_update_branding(self):
        self.client.force_login(self.user)
        response = self.client.post(self.url, self.data)
        self.assertEqual(response.status_code, 302)
        self.assertFalse(SiteBranding.objects.exists())

    def test_staff_updates_branding_and_resets_defaults(self):
        self.client.force_login(self.staff)
        self.assertEqual(self.client.get(self.url).status_code, 200)
        self.assertRedirects(self.client.post(self.url, self.data), self.url)
        self.assertContains(self.client.get(reverse("video_list")), "Training library")
        self.client.logout()
        self.assertContains(self.client.get(reverse("login")), "Acme Portal")
        self.client.force_login(self.staff)
        self.assertRedirects(self.client.post(self.url, {"action": "reset", "confirm_reset": "yes"}), self.url)
        self.assertFalse(SiteBranding.objects.exists())

    @override_settings(PRIVATE_PORTAL=True)
    def test_uploaded_image_available_to_signed_out_login(self):
        image = BytesIO()
        Image.new("RGB", (512, 512), "blue").save(image, format="PNG")
        self.client.force_login(self.staff)
        self.assertRedirects(self.client.post(self.url, {**self.data, "logo": SimpleUploadedFile("logo.png", image.getvalue(), content_type="image/png")}), self.url)
        self.client.logout()
        response = self.client.get(reverse("brand_asset", args=["logo"]))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "image/png")
        with Image.open(BytesIO(response.content)) as decoded:
            self.assertEqual(decoded.size, (256, 256))
        self.assertContains(self.client.get(reverse("login")), reverse("brand_asset", args=["logo"]))

    def test_invalid_upload_does_not_save(self):
        self.client.force_login(self.staff)
        response = self.client.post(self.url, {**self.data, "logo": SimpleUploadedFile("logo.svg", b"<svg/>", content_type="image/svg+xml")})
        self.assertEqual(response.status_code, 400)
        self.assertFalse(SiteBranding.objects.exists())

    def test_preview_and_save_feedback(self):
        self.client.force_login(self.staff)
        response = self.client.post(self.url, self.data, follow=True)
        self.assertContains(response, "Branding saved. Your changes are now live.")
        self.assertContains(response, "Current branding")
        self.assertContains(response, "Custom settings")
        self.assertContains(response, "Training library")

    def test_reset_requires_explicit_confirmation(self):
        self.client.force_login(self.staff)
        self.client.post(self.url, self.data)
        response = self.client.post(self.url, {"action": "reset"}, follow=True)
        self.assertContains(response, "Confirm restoration before resetting branding.")
        self.assertTrue(SiteBranding.objects.filter(pk=1).exists())
        response = self.client.post(self.url, {"action": "reset", "confirm_reset": "yes"}, follow=True)
        self.assertContains(response, "Deployment branding defaults restored.")
        self.assertFalse(SiteBranding.objects.exists())

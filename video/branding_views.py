from io import BytesIO

from django import forms
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.http import HttpResponse, Http404
from django.shortcuts import redirect, render
from django.views.decorators.http import require_GET, require_http_methods
from django.db import transaction
from PIL import Image, ImageOps

from .models import SiteBranding
from .services.branding import branding_defaults


class BrandingForm(forms.Form):
    site_name = forms.CharField(max_length=120)
    tagline = forms.CharField(max_length=240)
    headline = forms.CharField(max_length=240)
    subtitle = forms.CharField(max_length=500, widget=forms.Textarea(attrs={"rows": 3}))
    logo = forms.FileField(required=False, help_text="PNG, JPEG or WebP; up to 2 MB.")
    favicon = forms.FileField(required=False, help_text="PNG, JPEG or WebP; up to 2 MB.")
    remove_logo = forms.BooleanField(required=False, label="Use default logo")
    remove_favicon = forms.BooleanField(required=False, label="Use default favicon")

    def clean_image(self, name, size):
        upload = self.cleaned_data.get(name)
        if not upload:
            return None
        if upload.size > 2 * 1024 * 1024:
            raise forms.ValidationError("Image must be no larger than 2 MB.")
        try:
            with Image.open(upload) as image:
                if image.format not in {"PNG", "JPEG", "WEBP"} or image.width * image.height > 4_000_000:
                    raise ValueError("Unsupported image")
                image = ImageOps.exif_transpose(image).convert("RGBA")
                image.thumbnail((size, size))
                output = BytesIO()
                image.save(output, format="PNG")
                return output.getvalue()
        except (OSError, ValueError, Image.DecompressionBombError):
            raise forms.ValidationError("Choose a valid PNG, JPEG or WebP image up to 4 megapixels.")

    def clean_logo(self):
        return self.clean_image("logo", 256)

    def clean_favicon(self):
        return self.clean_image("favicon", 64)

    def clean(self):
        data = super().clean()
        for name in ("logo", "favicon"):
            if data.get(name) and data.get("remove_" + name):
                self.add_error(name, "Choose either a new image or the default, not both.")
        return data


@staff_member_required
@require_http_methods(["GET", "POST"])
def site_admin_branding(request):
    if request.method == "POST" and request.POST.get("action") == "reset":
        if request.POST.get("confirm_reset") != "yes":
            messages.error(request, "Confirm restoration before resetting branding.")
            return redirect("site_admin_branding")
        SiteBranding.objects.filter(pk=1).delete()
        messages.success(request, "Deployment branding defaults restored.")
        return redirect("site_admin_branding")
    current = SiteBranding.objects.filter(pk=1).first()
    initial = {key: getattr(current, key) for key in branding_defaults()} if current else branding_defaults()
    form = BrandingForm(request.POST if request.method == "POST" else None, request.FILES if request.method == "POST" else None, initial=initial)
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            row, _ = SiteBranding.objects.select_for_update().get_or_create(pk=1, defaults=branding_defaults())
            for name in branding_defaults():
                setattr(row, name, form.cleaned_data[name])
            for name in ("logo", "favicon"):
                if form.cleaned_data["remove_" + name]:
                    setattr(row, name, b"")
                elif form.cleaned_data[name] is not None:
                    setattr(row, name, form.cleaned_data[name])
            row.save()
        messages.success(request, "Branding saved. Your changes are now live.")
        return redirect("site_admin_branding")
    return render(request, "videos/site_admin_branding.html", {"form": form, "has_branding_override": current is not None}, status=400 if request.method == "POST" else 200)


@require_GET
def brand_asset(request, kind):
    if kind not in {"logo", "favicon"}:
        raise Http404
    data = SiteBranding.objects.filter(pk=1).values_list(kind, flat=True).first()
    if not data:
        raise Http404
    response = HttpResponse(bytes(data), content_type="image/png")
    response["Cache-Control"] = "no-cache"
    response["X-Content-Type-Options"] = "nosniff"
    return response

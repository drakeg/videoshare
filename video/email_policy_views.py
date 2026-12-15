from django import forms
from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods

from .models import SiteEmailPolicy
from .services.email_policy import pilot_email_enabled


class EmailPolicyForm(forms.Form):
    enabled = forms.BooleanField(required=False, label="Allow staff to email account setup and reset links")
    confirm = forms.BooleanField(label="Confirm this email delivery policy")


@user_passes_test(lambda user: user.is_active and user.is_superuser, login_url="login")
@require_http_methods(["GET", "POST"])
def site_admin_email_policy(request):
    form = EmailPolicyForm(
        request.POST if request.method == "POST" else None,
        initial={"enabled": pilot_email_enabled()},
    )
    if request.method == "POST" and form.is_valid():
        SiteEmailPolicy.objects.update_or_create(pk=1, defaults={"enabled": form.cleaned_data["enabled"]})
        messages.success(request, "Pilot email policy saved.")
        return redirect("site_admin_email_policy")
    return render(request, "videos/site_admin_email_policy.html", {
        "form": form,
        "enabled": pilot_email_enabled(),
        "from_address": settings.DEFAULT_FROM_EMAIL,
        "test_backend": settings.EMAIL_BACKEND in {
            "django.core.mail.backends.console.EmailBackend",
            "django.core.mail.backends.locmem.EmailBackend",
            "django.core.mail.backends.dummy.EmailBackend",
            "django.core.mail.backends.filebased.EmailBackend",
        },
    }, status=400 if request.method == "POST" else 200)

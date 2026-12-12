from django import forms
from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods

from .models import SiteAccessPolicy
from .services.access_policy import effective_access_policy


class AccessPolicyForm(forms.Form):
    private_portal = forms.BooleanField(required=False, label="Require sign-in to view portal content")
    allow_public_registration = forms.BooleanField(required=False, label="Allow public account registration")
    confirm = forms.BooleanField(label="Confirm these site-wide access changes")

    def clean(self):
        data = super().clean()
        if data.get("private_portal") and data.get("allow_public_registration"):
            self.add_error("allow_public_registration", "Disable public registration for a private portal.")
        return data


@user_passes_test(lambda user: user.is_active and user.is_superuser, login_url="login")
@require_http_methods(["GET", "POST"])
def site_admin_access_policy(request):
    policy = effective_access_policy(request)
    form = AccessPolicyForm(
        request.POST if request.method == "POST" else None,
        initial={"private_portal": policy.private_portal,
                 "allow_public_registration": policy.allow_public_registration},
    )
    if request.method == "POST" and form.is_valid():
        SiteAccessPolicy.objects.update_or_create(
            pk=1, defaults={name: form.cleaned_data[name] for name in
                            ("private_portal", "allow_public_registration")}
        )
        messages.success(request, "Access policy saved.")
        return redirect("site_admin_access_policy")
    return render(request, "videos/site_admin_access_policy.html",
                  {"form": form, "policy": policy},
                  status=400 if request.method == "POST" else 200)

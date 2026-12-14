from dataclasses import dataclass

from django.conf import settings

from video.models import SiteAccessPolicy


@dataclass(frozen=True)
class AccessPolicy:
    private_portal: bool
    allow_public_registration: bool


def effective_access_policy(request=None):
    if request is not None and hasattr(request, "_site_access_policy"):
        return request._site_access_policy
    row = SiteAccessPolicy.objects.filter(pk=1).values_list(
        "private_portal", "allow_public_registration"
    ).first()
    policy = AccessPolicy(*row) if row is not None else AccessPolicy(
        settings.PRIVATE_PORTAL, settings.ALLOW_PUBLIC_REGISTRATION
    )
    if request is not None:
        request._site_access_policy = policy
    return policy

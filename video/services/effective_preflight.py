from django.conf import settings
from video.models import SiteBranding
from video.services.access_policy import effective_access_policy
from video.services.email_policy import pilot_email_enabled
from video.services.pilot_preflight import run_pilot_preflight


class EffectiveSettings:
    """Read-only overlay; do not mutate process-wide Django settings."""

    def __init__(self):
        self.PILOT_USER_SETUP_EMAIL_ENABLED = pilot_email_enabled()
        policy = effective_access_policy()
        self.PRIVATE_PORTAL = policy.private_portal
        self.ALLOW_PUBLIC_REGISTRATION = policy.allow_public_registration
        branding = SiteBranding.objects.filter(pk=1).values(
            "site_name", "tagline", "headline", "subtitle"
        ).first()
        if branding is not None:
            self.SITE_NAME = branding["site_name"]
            self.SITE_TAGLINE = branding["tagline"]
            self.HOME_HEADLINE = branding["headline"]
            self.HOME_SUBTITLE = branding["subtitle"]

    def __getattr__(self, name):
        return getattr(settings, name)


def check_effective_readiness(*, profile="public", deployment=False):
    return run_pilot_preflight(EffectiveSettings(), profile=profile, deployment=deployment)

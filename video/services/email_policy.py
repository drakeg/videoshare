from django.conf import settings

from video.models import SiteEmailPolicy


def pilot_email_enabled():
    enabled = SiteEmailPolicy.objects.filter(pk=1).values_list("enabled", flat=True).first()
    return bool(getattr(settings, "PILOT_USER_SETUP_EMAIL_ENABLED", False)) if enabled is None else enabled

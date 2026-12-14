from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render
from django.views.decorators.http import require_GET
from django.db import DatabaseError

from .services.effective_preflight import check_effective_readiness


@staff_member_required
@require_GET
def site_admin_readiness(request):
    profile = request.GET.get("profile", "private")
    if profile not in {"public", "private"}:
        profile = "private"
    deployment = request.GET.get("deployment") == "yes"
    try:
        results = check_effective_readiness(profile=profile, deployment=deployment)
    except DatabaseError:
        return render(request, "videos/site_admin_readiness.html",
                      {"unavailable": True, "profile": profile, "deployment": deployment},
                      status=503)
    counts = {status: sum(result.status == status for result in results)
              for status in ("PASS", "WARN", "FAIL")}
    return render(request, "videos/site_admin_readiness.html",
                  {"results": results, "counts": counts, "profile": profile,
                   "deployment": deployment})

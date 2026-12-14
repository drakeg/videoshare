# Deployment readiness

Staff can open Site Administration → Deployment readiness. Select the public or private profile and optionally production checks. Results use current database branding and access policy, falling back to deployment defaults when no override exists. Infrastructure settings remain read-only. The pilot_check CLI uses the same effective values. A failed database lookup cannot be treated as a passing check. This is a configuration check, not an external penetration test or storage permission audit.

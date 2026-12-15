# Pilot email policy

Superusers can enable or disable optional staff-triggered setup/reset email in Site Administration → Pilot email settings. The database policy overrides the installation default. Saving never sends mail. Existing manual links remain available. Bulk import does not automatically email users. The configured sender is visible, but SMTP credentials and transport are deployment-managed. Readiness checks use the effective policy. Test or non-delivery backends cannot demonstrate actual delivery; verify the mail provider separately. Normal database migrations are required.

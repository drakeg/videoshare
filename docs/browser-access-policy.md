# Browser-managed portal access

A superuser can open Site Administration → Access policy and choose public or sign-in-required content access and whether public account registration is enabled. Private portals must have public registration closed when saved through the GUI. Confirmation is required. Existing accounts, password recovery and administrator sign-in remain available. Deployment environment settings are defaults until the first database override. Branding reset does not reset access policy. Back up the database before deployment and apply migrations normally.

This controls application access, not infrastructure or external storage permissions. Confirm public-facing media storage configuration separately before hosting confidential material. No live payments or paid services are introduced.

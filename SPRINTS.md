# Sprint plan

## Product direction

VideoShare is being developed as an open-source, self-hostable video platform with a commercialization hypothesis around SMBs and creator-led businesses that need a branded, controllable video hub without building their own platform.

Completed historical sprint detail remains in `docs/roadmap.md`. This file is the concise current plan.

## Recently completed

- Repository standards adoption (#281)
- Private portal mode (#283)
- Category directory search/pagination (#279)
- SMB pilot configuration: branding + registration control (#285)
- Stripe 17.1 runtime update (#280)

## Completed sprint — SMB pilot deployment preflight

**Delivered:** read-only PASS/WARN/FAIL preflight service and `manage.py pilot_check` with public/private profiles, deployment hardening, focused regression coverage, and operator documentation.

**Verification:** focused Docker 11/11; GitHub Actions run #648 passed all 945 tests with one expected skip; real local public preflight reported 4 PASS / 2 WARN / 0 FAIL.

## Completed sprint — Accessibility regression gate

**Delivered:** rendered-HTML structural accessibility auditing, critical design-token contrast checks, core viewer/auth/creator/private-pilot coverage, and two contrast fixes.

**Verification:** focused Docker 7/7; GitHub Actions run #650 passed all 952 tests with one expected skip; repository standards passed.

## Completed sprint — Local Docker test parity

**Delivered:** configurable `DJANGO_TEST_PROCESSES`, matching Docker/CI parallel execution, regression coverage, and developer documentation.

**Verification:** GitHub Actions run #652 passed all 953 tests with one expected skip; Compose and shell-runner behavior verified locally. Full local container execution remains blocked by the host Docker daemon and is not claimed as passed.

## Completed sprint — Closed pilot user provisioning

**Delivered:** staff-only Pilot Users page, ordinary-user provisioning, secure password-setup links, branded password recovery, accessibility coverage, and operator documentation.

**Verification:** focused Docker 15/15; GitHub Actions run #660 passed all 961 tests with one expected skip; repository standards passed.

## Completed sprint — Existing pilot user reset links

**Delivered:** staff-only reset/setup-link generation for active ordinary users, eligibility enforcement, branded output, and password/account-state safety coverage.

**Verification:** focused Docker 14/14; GitHub Actions run #662 passed all 968 tests with one expected skip; repository standards passed.

## Completed sprint — Bulk pilot user CSV import

**Delivered:** staff-only bounded CSV import, complete pre-validation, atomic ordinary-user creation, duplicate/collision safeguards, and downloadable setup-link CSV output.

**Verification:** focused Docker 10/10; GitHub Actions run #664 passed all 978 tests with one expected skip; repository standards passed.

## Completed sprint — Optional pilot-user setup email

**Delivered:** disabled-by-default provider-agnostic setup/reset email delivery for individual pilot users, manual-link fallback, preflight warnings, and operator documentation.

**Verification:** focused Docker email/preflight 23/23; accessibility 8/8; GitHub Actions run #666 passed all 990 tests with one expected skip; repository standards passed.

## Completed sprint — Pilot user directory management

**Delivered:** bounded username/email/name search, account-state filtering, 50-user pagination, and preserved directory state.

**Verification:** GitHub Actions run #669 passed all 999 tests with one expected skip; repository standards passed.

## Completed sprint — Pilot onboarding status visibility

**Delivered:** last-successful-sign-in display, explicit Never signed in state, composable onboarding filtering, and preserved directory state.

**Verification:** GitHub Actions run #671 passed all 1004 tests with one expected skip; repository standards passed.

## Completed sprint — Pilot user access-state controls

**Delivered:** audited in-directory suspend/reactivate controls for ordinary pilot users with required reasons and safe return-state preservation.

**Verification:** GitHub Actions run #674 passed all 1012 tests with one expected skip; repository standards passed.

## Completed sprint — Filtered pilot user directory export

**Delivered:** staff-only filtered CSV export with directory filter parity, all-match cohort output, spreadsheet-safe text handling, and strict secret exclusion.

**Verification:** GitHub Actions run #676 passed all 1018 tests with one expected skip; repository standards passed.

## Completed sprint — VideoShare identity cleanup

**Delivered:** repository/runtime identity aligned to `drakeg/videoshare`, Django project package renamed to `videoshare`, legacy branding guardrails added, Docker/Terraform/badges updated.

## Completed sprint — Category detail filtering and pagination

**Goal:** Keep growing category collections usable with scoped search, sorting, upload-date filters, and pagination while preserving centralized visibility rules.

**Delivered:** in-category search, newest/views/likes sorting, upload-date filters, 24-item pagination, filter-preserving navigation, regression coverage, and sprint documentation. Merged in PR #299.

No live payment activation or paid infrastructure is required.


## Completed sprint — Discovery affinity ranking

**Goal:** Improve personalized recommendations using explainable first-party viewing affinity while preserving visibility/privacy boundaries.

**Delivered:** weighted category/channel affinity, explicit tag/hashtag weighting, deterministic tie-breakers, and regression coverage for stronger repeated interests and channel-based recommendations. Merged in PR #300.


## Completed sprint — White-label homepage branding

**Goal:** Let an SMB pilot present customer-specific homepage messaging without code changes.

**Delivered in PR #301:** environment-driven site tagline, homepage headline/subtitle, shared branding context, meta description branding, pilot-preflight validation, regression coverage, and operator documentation.


## Completed sprint — Private portal sign-in experience

**Goal:** Present customer branding at sign-in and hide inaccessible discovery navigation for anonymous private-portal visitors.

**Acceptance:** Public and authenticated navigation remain unchanged; password recovery and registration policy remain available; focused regression tests and full CI pass before closure.

**Verification:** Merged in PR #303 after Django and repository standards passed.

## Completed sprint — Editorial media library visual refresh

**Scope:** Shared shell, navigation, discovery hero/cards, playback surfaces, focus and responsive refinements. See `docs/editorial-visual-refresh.md`. Merged in PR #304 after Django and repository standards passed; manual visual QA pending.


## Completed sprint — Watch-next topic relevance

Prioritize shared tags and hashtags before category/channel fallback; preserve visibility, deterministic newest-first ordering within each tier, and the eight-video limit. Merged in PR #305; Django and repository standards passed.


## Completed sprint — Creator workspace refresh

**Goal:** Unify library, analytics and comment moderation navigation, surface filtered counts and thumbnails, and improve accessible filter controls. Preserve existing search, pagination, authorization and bulk actions. Merged in PR #306; Django and repository standards passed; manual visual checks pending.


## Completed sprint — Extended creator workspace

Centralize permission-aware creator navigation, extend it to audience, trash, upload and editing, improve audience heading/table semantics and trash result counts. Preserve existing authorization and media forms. Merged in PR #307; Django and repository standards passed; visual QA pending.


## Completed sprint — Customer branding assets

Staff-only Site Settings with database-backed text and bounded raster image uploads, reset to deployment defaults, private-login asset delivery, optional environment defaults, and regression coverage. See `docs/customer-brand-assets.md`. Merged in PR #308; Django and repository standards passed; manual visual QA pending.


## Completed sprint — Branding settings preview and reset protection

Display saved logo, favicon, homepage messaging and override status. Provide explicit save/reset feedback and enforce reset confirmation server-side. Preserve staff authorization and existing deployment defaults. Merged in PR #309; Django and repository standards passed; visual QA pending.


## Completed sprint — Browser-managed access policy

Superuser-only database-backed access and registration settings, confirmation, private registration validation, independent branding reset, deployment defaults and regression coverage. Merged in PR #311.


## Completed sprint — Effective deployment readiness

Use saved branding and access policy for CLI and staff-only browser checks. Preserve read-only behavior, report profile mismatches, and add regression coverage. Merged in PR #314; Django and repository standards passed.


## Current sprint — Browser-managed pilot email policy

Superuser-only database toggle, effective delivery and readiness checks, customer branding in setup emails, and regression coverage. CI pending.

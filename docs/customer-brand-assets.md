# Site Settings — customer branding

Staff can open Site Administration → Site Settings to change the site name, tagline, homepage headline and description, and upload a logo or favicon. Save applies immediately. Restore deployment defaults removes the database override. Individual image reset uses the configured deployment asset (or the built-in identity).

PNG, JPEG and WebP uploads are limited to 2 MB and 4 megapixels, decoded and re-encoded as PNG at a maximum of 256×256 for logos or 64×64 for favicons. Images are stored in the database and served from a dedicated public endpoint so signed-out private portal users can see them. Never upload confidential images. No external URL or SVG upload support.

Existing environment variables are optional installation defaults. Database overrides take precedence. Back up the database to preserve branding. Run normal migrations on deployment.

# Customer branding assets

Optional deployment settings allow each independent VideoShare installation to use its own logo and favicon without template changes.

1. Place customer-owned PNG, WebP, JPEG or ICO images under `video/static/branding/` in the deployment checkout. Use a square image for the header logo; PNG or ICO is recommended for the favicon.
2. Set `DJANGO_SITE_LOGO=branding/customer/logo.png` and `DJANGO_SITE_FAVICON=branding/customer/icon.ico` in the deployment environment. Paths are relative to static storage, not filesystem paths or URLs.
3. Ensure the files are included when building the image and running collectstatic; restart the service. For the local Compose bind mount, restart the web service to collect static files.
4. Verify the homepage and private sign-in screen at mobile and desktop widths. Empty or invalid settings retain the original mark or favicon. A valid path to a missing file must be corrected by the operator; file existence is not checked on every request.

Remote URLs, traversal paths, and SVG uploads are intentionally unsupported. The assets are public static files, even for private portals: never place confidential content there. No database migrations or new dependencies are required.

CI covers rendering and path rejection; manual browser and Docker checks remain required.

## Saved appearance and reset safety

Site Settings shows the currently saved header, browser tab and homepage copy. Preview reflects saved settings, not unsaved form edits. Saving displays a success message; restoring defaults requires explicit confirmation, validated on the server. The reset control is only displayed when an override exists.

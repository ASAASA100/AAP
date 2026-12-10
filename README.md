# AAP — ascendingaipartners.com (v1.11)

Static marketing site for Ascending AI Partners: Responsible & Trustworthy AI, workflow reengineering, becoming AI-native.

- `build.py` — generates every HTML page, `sitemap.xml`, `robots.txt`, `llms.txt` and `/.well-known/security.txt` into `public/`
- `public/assets/` — CSS and JS (no framework, no cookies)
- `binary/*.b64` + `render-build.sh` — images stored as base64, decoded at build time
- `render.yaml` — Render Blueprint: static site, custom domains, HTTP security headers (HSTS, CSP, X-Frame-Options, etc.)

Render build: `python3 build.py && bash render-build.sh`, publish `./public`. Auto-deploys on push to `main`.

Config: `AAP_CONFIG` at the top of `public/assets/site.js` (contact email, booking link).
Contact form posts to FormSubmit → info@ascendingaipartners.com (first submission triggers a one-time activation email).

SEO/GEO: per-page titles, descriptions, canonical, Open Graph, JSON-LD (Organization, ProfessionalService, Service, FAQPage, BreadcrumbList), sitemap, llms.txt, AI crawlers allowed in robots.txt.

Usage counts (AAP-WEB-R08): `site.js` posts anonymous events (page_view, cta_click, booking_click, email_click, tool_open, form_start, enquiry_submit) to the insert-only Supabase table `aap_site_events`. No cookie, visitor id or IP is stored; Do Not Track and Global Privacy Control are honoured. Read the daily funnel with `select * from aap_site_funnel_daily;`.

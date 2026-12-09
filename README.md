# AAP — ascendingaipartners.com (v1.3)

Static marketing site for AI Ascending Partners: Responsible & Trustworthy AI, workflow reengineering, becoming AI-native.

- `build.py` — generates every HTML page, `sitemap.xml`, `robots.txt`, `llms.txt` and `/.well-known/security.txt` into `public/`
- `public/assets/` — CSS and JS (no framework, no analytics, no cookies)
- `binary/*.b64` + `render-build.sh` — images stored as base64, decoded at build time
- `render.yaml` — Render Blueprint: static site, custom domains, HTTP security headers (HSTS, CSP, X-Frame-Options, etc.)

Render build: `python3 build.py && bash render-build.sh`, publish `./public`. Auto-deploys on push to `main`.

Config: `AAP_CONFIG` at the top of `public/assets/site.js` (contact email, booking link).
Contact form posts to FormSubmit → info@ascendingaipartners.com (first submission triggers a one-time activation email).

SEO/GEO: per-page titles, descriptions, canonical, Open Graph, JSON-LD (Organization, ProfessionalService, Service, FAQPage, BreadcrumbList), sitemap, llms.txt, AI crawlers allowed in robots.txt.

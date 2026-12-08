# Kenz-Awesome Fashion

A Django fashion portfolio website.

## Project structure

- `web/` — Django project configuration and root URL routing.
- `homepage/` — app models, forms, views, templates and static assets.
- `homepage/static/css/` — CSS separated by responsibility:
  - `tokens.css`: colours, typography and shared design tokens.
  - `base.css`: reset, header, navigation and reusable elements.
  - `home.css`: homepage.
  - `about.css`: About page and sticky editorial image.
  - `gallery.css`: scrapbook gallery and image lightbox.
  - `contact.css`: contact form.
  - `footer.css`: site-wide footer.
- `media/gallery/` — uploaded gallery photographs.

## Run locally

1. Create and activate a virtual environment.
2. Install dependencies: `pip install -r requirements.txt`
3. Run migrations: `python manage.py migrate`
4. Create an admin account if needed: `python manage.py createsuperuser`
5. Start the server: `python manage.py runserver`
6. Open `/` for the website and `/admin/` to manage gallery photographs.

## Gallery management

Add photographs through Django admin at `/admin/`. Each gallery entry needs a title and an image. The gallery page arranges these records as scrapbook-style paper prints.

## Important notes

- The supplied SQLite database is retained so existing gallery records and enquiries are not discarded. Treat it as private; do not publish it or commit it to a public repository.
- The existing WhatsApp enquiry hand-off is retained in `homepage/views.py`. Set `WHATSAPP_BUSINESS_NUMBER` to the correct international-format business number before deployment.
- The included settings are for local development, not production. Set a private `DJANGO_SECRET_KEY`, configure `DJANGO_DEBUG=False`, and set `DJANGO_ALLOWED_HOSTS` before publishing.
- Empty social-media links were removed rather than presenting non-working links. Add the real business social URLs when available.

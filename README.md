# MyProject — Django without a Database

A minimal Django project with **no database**. No models, no migrations, no ORM — just views, URLs, and templates.

## Quickstart

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the dev server
python manage.py runserver
```

Visit http://127.0.0.1:8000/

## Project Structure

```
myproject/
├── manage.py
├── requirements.txt
├── myproject/
│   ├── settings.py      # DATABASES = {} (empty)
│   ├── urls.py
│   └── wsgi.py
└── myapp/
    ├── views.py         # All logic lives here (in-memory data)
    ├── urls.py
    └── templates/
        └── myapp/
            ├── base.html
            ├── home.html
            ├── about.html
            └── contact.html
```

## Routes

| URL          | View         | Description             |
|--------------|--------------|-------------------------|
| `/`          | `home`       | Landing page            |
| `/about/`    | `about`      | Team page               |
| `/contact/`  | `contact`    | Contact form (POST)     |
| `/api/team/` | `api_team`   | JSON API endpoint       |

## Why no database?

- `DATABASES = {}` in `settings.py` — Django is happy with this.
- `django.contrib.auth`, `django.contrib.admin`, and `django.contrib.sessions` are **not** in `INSTALLED_APPS` (they all require DB tables).
- Data lives in plain Python lists/dicts in `views.py`.

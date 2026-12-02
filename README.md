## **Django CRUD Project – Step-by-Step Commands**

**Step 1: Install Django**

```
pip install django
```

**Step 2: Create Django Project**

```
django-admin startproject Djp
```

**Step 3: Navigate to Project**

```
cd Djp
```

**Step 4: Create Django App**

```
python manage.py startapp inventory
```

**Step 5: Install Bootstrap integration for Django templates**

```
pip install django-bootstrap5
```

**Step 6: Run the Development Server**

```
python manage.py runserver
```

## **Manually create these files in VS Code**

```
inventory/
├── urls.py
└── templates/
    └── inventory/
        ├── base.html
        ├── Nav.html
        ├── home.html
        ├── add.html
        ├── update.html
        └── delete.html
```

## **Template concepts to use**

- **Bootstrap 5** — responsive layout, navbar, forms, buttons, and tables.
- **Jinja-style Django templates** — Django uses its own template language, which supports similar concepts.
- `{% extends 'inventory/base.html' %}` — reuse the base template.
- `{% include 'inventory/Nav.html' %}` — include the navigation bar.
- `{% block content %}` — define page-specific content.
- `{{ variable }}` — display dynamic data.
- `{% for item in items %}` — loop through records.
- `{% if condition %}` — conditionally display content.

**Note:** Add `inventory` and `django_bootstrap5` to `INSTALLED_APPS` in `Djp/settings.py` when configuring the project. No migration commands are included.

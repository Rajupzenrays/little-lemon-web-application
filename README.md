# Little Lemon Web Application

Django REST API for the Little Lemon restaurant capstone project — serves a static
home page and provides API endpoints for menu items, table bookings, and user
registration/authentication.

## Requirements

- Python 3.10+
- pip

## 1. Clone the repository

```bash
git clone <your-github-repo-url>
cd LittleLemon
```

## 2. Create and activate a virtual environment

A virtual environment keeps this project's dependencies separate from the rest of
your system's Python packages.

```bash
python3 -m venv ../littlelemon-venv
source ../littlelemon-venv/bin/activate
```

(On Windows: `..\littlelemon-venv\Scripts\activate`)

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

This installs:
- `django` — the web framework
- `djangorestframework` — for building the REST API

## 4. Set up the database

Django needs to create its database tables before the app can run.

```bash
python manage.py migrate
```

## 5. Create an admin user (optional, for the Django admin panel)

```bash
python manage.py createsuperuser
```

Follow the prompts to set a username, email, and password.

## 6. Run the development server

```bash
python manage.py runserver
```

The app will be available at **http://127.0.0.1:8000/**

- `/` — static home page
- `/admin/` — Django admin panel
- `/api/...` — REST API endpoints (see [Readme.txt](Readme.txt) for the full list)

## 7. Run the tests

```bash
python manage.py test restaurant
```

## Project structure

```
LittleLemon/
├── manage.py              # command-line entry point (migrate, runserver, test)
├── requirements.txt        # Python dependencies
├── Readme.txt               # API paths for peer review testing
├── littlelemon/            # project settings & root URL routing
│   ├── settings.py
│   └── urls.py
└── restaurant/              # the app: menu & booking logic
    ├── models.py            # Menu and Booking database tables
    ├── views.py             # request handling logic
    ├── serializers.py       # model <-> JSON conversion
    ├── urls.py               # /api/... routes
    ├── admin.py
    ├── tests.py
    └── templates/index.html # static home page
```

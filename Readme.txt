Little Lemon Web Application - API paths for peer testing
============================================================

Base URL (when running locally): http://127.0.0.1:8000/

Static HTML page:
    /                               GET     Little Lemon home page (static HTML)

Menu items:
    /api/menu-items/                GET     List all menu items
    /api/menu-items/                POST    Create a menu item (auth required)
    /api/menu-items/<id>/           GET     Retrieve a single menu item
    /api/menu-items/<id>/           PUT     Update a menu item (auth required)
    /api/menu-items/<id>/           DELETE  Delete a menu item (auth required)

Table bookings:
    /api/bookings/                  GET     List all bookings
    /api/bookings/                  POST    Create a booking (auth required)
    /api/bookings/<id>/             GET     Retrieve a single booking
    /api/bookings/<id>/             PUT     Update a booking (auth required)
    /api/bookings/<id>/             DELETE  Delete a booking (auth required)

Users / authentication:
    /api/users/register/            POST    Register a new user
                                             body: {"username", "email", "password"}
                                             returns: {"id", "username", "token"}
    /api/users/login/               POST    Obtain an auth token
                                             body: {"username", "password"}
                                             returns: {"token"}

Authenticated requests must include the header:
    Authorization: Token <token-value>

Django admin:
    /admin/                         Superuser login (username: admin)

How to run locally:
    1. python3 -m venv littlelemon-venv
    2. littlelemon-venv/bin/pip install django djangorestframework
    3. cd LittleLemon
    4. ../littlelemon-venv/bin/python manage.py migrate
    5. ../littlelemon-venv/bin/python manage.py runserver

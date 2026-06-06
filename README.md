# django-url-lockdown

[![PyPI version](https://img.shields.io/pypi/v/django-url-lockdown.svg)](https://pypi.org/project/django-url-lockdown/)
[![Python versions](https://img.shields.io/pypi/pyversions/django-url-lockdown.svg)](https://pypi.org/project/django-url-lockdown/)
[![Django versions](https://img.shields.io/badge/Django-5.2-092E20.svg)](https://www.djangoproject.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Password protect or lockdown URLs from the Django admin interface.

> **Status:** under development.

## Requirements

- Python 3.10+
- Django 5.2 (LTS)

## Installation

```bash
pip install django-url-lockdown
```

## Usage

Add the app and middleware to your Django settings:

```python
INSTALLED_APPS = [
    # ...
    "urllockdown",
]

MIDDLEWARE = [
    # ...
    "django.contrib.sessions.middleware.SessionMiddleware",
    "urllockdown.middleware.UrlLockdownMiddleware",
]
```

Configure the behavior (all keys optional):

```python
URL_LOCKDOWN = {
    "ENABLED": True,
    "SESSION_KEY": "urllocks-allow",
    "LOGOUT_KEY": "logout",
}
```

Run migrations, then add the URLs you want to lock from the Django admin:

```bash
python manage.py migrate
```

## Development

```bash
python -m venv .venv && source .venv/bin/activate
pip install "Django>=5.2,<5.3" ruff
python runtests.py
ruff check urllockdown/ runtests.py
```

## License

[MIT](LICENSE)

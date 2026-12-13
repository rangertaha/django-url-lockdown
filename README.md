# django-url-lockdown

[![test](https://github.com/rangertaha/django-url-lockdown/actions/workflows/test.yml/badge.svg)](https://github.com/rangertaha/django-url-lockdown/actions/workflows/test.yml)
[![Python versions](https://img.shields.io/badge/python-3.10%2B-blue.svg)](pyproject.toml)
[![Django versions](https://img.shields.io/badge/Django-5.2-092E20.svg)](https://www.djangoproject.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Password protect or lockdown URLs from the Django admin interface.

> **Status:** under development.

## Requirements

- Python 3.10+
- Django 5.2 (LTS)

## Installation

It's not on PyPI yet, so install it from GitHub:

```bash
pip install git+https://github.com/rangertaha/django-url-lockdown.git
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

# django-url-lockdown

[![CI](https://github.com/rangertaha/django-url-lockdown/actions/workflows/ci.yml/badge.svg)](https://github.com/rangertaha/django-url-lockdown/actions/workflows/ci.yml)
[![Coverage](https://img.shields.io/endpoint?url=https://rangertaha.github.io/django-url-lockdown/coverage.json)](https://github.com/rangertaha/django-url-lockdown/actions/workflows/pages.yml)
[![PyPI](https://img.shields.io/pypi/v/django-url-lockdown)](https://pypi.org/project/django-url-lockdown/)
[![Python versions](https://img.shields.io/pypi/pyversions/django-url-lockdown)](https://pypi.org/project/django-url-lockdown/)
[![Docs](https://img.shields.io/badge/docs-github.io-blue)](https://rangertaha.github.io/django-url-lockdown/)
[![License](https://img.shields.io/github/license/rangertaha/django-url-lockdown)](LICENSE)

Password protect or lockdown URLs from the Django admin interface.

Add a URL and a password in the admin, and visitors to that URL get a password
form instead of the page. Once they enter the password the URL stays unlocked
for the rest of their session.

## Requirements

* Python 3.12+
* [Django](https://www.djangoproject.com/) 5.2 (LTS)

## Installation

```bash
pip install django-url-lockdown
```

## Configuration

Add the app and the middleware to your settings. The middleware goes after
`SessionMiddleware` and `CsrfViewMiddleware`:

```python
INSTALLED_APPS = [
    # ...
    'django.contrib.sessions',
    'urllockdown',
]

MIDDLEWARE = [
    # ...
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'urllockdown.middleware.UrlLockdownMiddleware',
]
```

The lockdown is off until you enable it. The other keys are optional:

```python
URL_LOCKDOWN = {
    'ENABLED': True,
    'SESSION_KEY': 'urllocks-allow',
    'LOGOUT_KEY': 'logout',
}
```

Then create the tables:

```bash
python manage.py migrate
```

## Usage

In the admin, add a lock page with the title, text and error message to show,
then add a URL with the path and password. The path has to match
`request.path` exactly, for example `/private/`.

Visiting `/private/` now shows the password form. The right password unlocks it
for that session, and `/private/?logout` locks it again.

To change how the lock page looks, override the `urllockdown/form.html`
template. See the [docs](https://rangertaha.github.io/django-url-lockdown/) for
the template variables and settings.

## Development

```bash
uv sync --extra docs
uv run pytest
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for the full set of checks.

## License

[MIT](LICENSE)

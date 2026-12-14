# Usage

## Installation

```bash
pip install django-url-lockdown
```

Add the app and the middleware to your settings. The middleware needs the
sessions framework, so it goes after `SessionMiddleware`, and after
`CsrfViewMiddleware` when you use it:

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

Then create the tables:

```bash
python manage.py migrate
```

## Settings

All keys are optional. The middleware is off until `ENABLED` is `True`.

```python
URL_LOCKDOWN = {
    'ENABLED': True,
    'SESSION_KEY': 'urllocks-allow',
    'LOGOUT_KEY': 'logout',
}
```

`ENABLED`
: Turns the lockdown on. Defaults to `False`.

`SESSION_KEY`
: The session key that holds the URLs a visitor has unlocked. Defaults to
  `urllocks-allow`.

`LOGOUT_KEY`
: A query string key that locks the current URL again for the session.
  Defaults to `logout`.

## Locking a URL

In the Django admin, add a lock page with the title, text and error
message to show, then add a URL with the path, the password and the lock
page to use.

The path is matched exactly against `request.path`, so `/private/` doesn't
lock `/private/page/` or `/private` (without the trailing slash).

A visitor to a locked path gets the lock page with a password form. A correct
password unlocks that path for their session and redirects back to it. A wrong
password shows the lock page's error message, or "Incorrect password." if it
has none. Changing a URL's password locks it again for everyone who unlocked
it with the old one.

To lock the path again, visit it with the logout key in the query string:

```text
/private/?logout
```

When `CsrfViewMiddleware` is in `MIDDLEWARE`, the password form is checked for
a CSRF token like any other form.

## Templates

The lock page is rendered from `urllockdown/form.html` with these variables:

- `form`: the password form
- `lockpage`: the `LockPage` for the URL
- `url`: the locked `URL`

To change the look, add your own `urllockdown/form.html` to a template
directory that comes before the app's templates.

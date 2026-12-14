"""Configuration for django-url-lockdown.

Configure in your project's settings::

    URL_LOCKDOWN = {
        'ENABLED': False,
        'SESSION_KEY': 'urllocks-allow',
        'LOGOUT_KEY': 'logout',
    }
"""

from typing import Any

from django.conf import settings

DEFAULTS: dict[str, Any] = {
    'ENABLED': False,
    'SESSION_KEY': 'urllocks-allow',
    'LOGOUT_KEY': 'logout',
}


def get(name: str) -> Any:
    """Return the ``URL_LOCKDOWN`` value for ``name``, or its default."""
    return getattr(settings, 'URL_LOCKDOWN', {}).get(name, DEFAULTS[name])


def __getattr__(name: str) -> Any:
    if name in DEFAULTS:
        return get(name)
    raise AttributeError(f'module {__name__!r} has no attribute {name!r}')

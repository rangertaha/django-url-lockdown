"""Configuration for django-url-lockdown.

Configure in your project's settings::

    URL_LOCKDOWN = {
        'ENABLED': False,
        'SESSION_KEY': 'urllocks-allow',
        'LOGOUT_KEY': 'logout',
    }
"""
from django.conf import settings

LOCKDOWN = getattr(settings, 'URL_LOCKDOWN', {})

ENABLED = LOCKDOWN.get('ENABLED', False)

SESSION_KEY = LOCKDOWN.get('SESSION_KEY', 'urllocks-allow')

LOGOUT_KEY = LOCKDOWN.get('LOGOUT_KEY', 'logout')

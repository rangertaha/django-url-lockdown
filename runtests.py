#!/usr/bin/env python
"""Stand-alone test runner for django-url-lockdown.

Configures a minimal Django project in memory and runs the app's test suite::

    python runtests.py
"""
import sys

import django
from django.conf import settings


def main():
    settings.configure(
        DEBUG=True,
        DATABASES={
            'default': {
                'ENGINE': 'django.db.backends.sqlite3',
                'NAME': ':memory:',
            }
        },
        INSTALLED_APPS=[
            'django.contrib.contenttypes',
            'django.contrib.auth',
            'django.contrib.sessions',
            'urllockdown',
        ],
        MIDDLEWARE=[
            'django.contrib.sessions.middleware.SessionMiddleware',
            'urllockdown.middleware.UrlLockdownMiddleware',
        ],
        TEMPLATES=[
            {
                'BACKEND': 'django.template.backends.django.DjangoTemplates',
                'DIRS': [],
                'OPTIONS': {
                    'loaders': [
                        (
                            'django.template.loaders.locmem.Loader',
                            {
                                'base.html': (
                                    '{% block title %}{% endblock %}'
                                    '{% block content %}{% endblock %}'
                                ),
                            },
                        ),
                        'django.template.loaders.app_directories.Loader',
                    ],
                },
            }
        ],
        DEFAULT_AUTO_FIELD='django.db.models.BigAutoField',
        USE_TZ=True,
    )
    django.setup()

    from django.test.utils import get_runner

    test_runner = get_runner(settings)()
    failures = test_runner.run_tests(['urllockdown'])
    sys.exit(bool(failures))


if __name__ == '__main__':
    main()

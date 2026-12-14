"""Application configuration for django-url-lockdown."""

from django.apps import AppConfig


class UrlLockdownConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'urllockdown'
    verbose_name = 'URL Lockdown'

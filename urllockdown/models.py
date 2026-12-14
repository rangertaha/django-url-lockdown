"""Data models for django-url-lockdown."""

from django.db import models
from django.utils.translation import gettext_lazy as _


class LockPage(models.Model):
    title = models.CharField(_('Title'), max_length=512, blank=True, null=True)
    text = models.TextField(_('Text'), blank=True, null=True)
    error = models.TextField(_('Error Message'), blank=True, null=True)

    def __str__(self) -> str:
        return self.title or ''


class URL(models.Model):
    pattern = models.CharField(_('URL Pattern'), max_length=512)
    password = models.CharField(_('Password'), max_length=512)
    lockpage = models.ForeignKey(LockPage, on_delete=models.CASCADE)

    def __str__(self) -> str:
        return self.pattern

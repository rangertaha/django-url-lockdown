"""Admin registration for django-url-lockdown."""

from django.contrib import admin

from .models import URL, LockPage


@admin.register(LockPage)
class LockPageAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'text', 'error')
    search_fields = ('id', 'title', 'text', 'error')
    ordering = ['id', 'title', 'text', 'error']
    list_display_links = ('title',)


@admin.register(URL)
class URLAdmin(admin.ModelAdmin):
    list_display = ('pattern', 'lockpage')
    search_fields = ('id', 'pattern')
    ordering = ['id', 'pattern']
    list_display_links = ('pattern',)

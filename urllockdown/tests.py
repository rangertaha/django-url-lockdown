"""Tests for django-url-lockdown."""
from django.http import HttpResponse
from django.test import RequestFactory, TestCase

from urllockdown.forms import URLForm
from urllockdown.middleware import UrlLockdownMiddleware
from urllockdown.models import URL, LockPage


def _ok(request):
    return HttpResponse('ok')


class ModelTests(TestCase):
    def test_lockpage_str(self):
        self.assertEqual(str(LockPage(title='Secret')), 'Secret')

    def test_lockpage_str_without_title(self):
        self.assertEqual(str(LockPage()), '')

    def test_url_str(self):
        self.assertEqual(str(URL(pattern='/private/')), '/private/')


class FormTests(TestCase):
    def test_password_field_present(self):
        self.assertIn('password', URLForm().fields)


class MiddlewareTests(TestCase):
    def setUp(self):
        self.factory = RequestFactory()

    def _middleware(self, enabled):
        mw = UrlLockdownMiddleware(_ok)
        mw.enabled = enabled
        return mw

    def test_disabled_passes_through(self):
        mw = self._middleware(enabled=False)
        response = mw(self.factory.get('/private/'))
        self.assertEqual(response.content, b'ok')

    def test_enabled_non_matching_passes_through(self):
        mw = self._middleware(enabled=True)
        response = mw(self.factory.get('/public/'))
        self.assertEqual(response.content, b'ok')

    def test_enabled_matching_is_locked(self):
        lockpage = LockPage.objects.create(title='Locked')
        URL.objects.create(pattern='/private/', password='pw', lockpage=lockpage)
        mw = self._middleware(enabled=True)
        # A matching path is intercepted before reaching the view.
        result = mw.authorize(self.factory.get('/private/'))
        self.assertIsNotNone(result)

    def test_authorize_returns_none_for_unprotected_path(self):
        mw = self._middleware(enabled=True)
        self.assertIsNone(mw.authorize(self.factory.get('/anything/')))

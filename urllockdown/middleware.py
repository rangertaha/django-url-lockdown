"""Middleware to password protect specific URLs."""

from collections.abc import Callable

from django.conf import settings as django_settings
from django.contrib.sessions.backends.base import SessionBase
from django.core.exceptions import ImproperlyConfigured
from django.http import HttpRequest, HttpResponse, HttpResponseRedirect
from django.middleware.csrf import CsrfViewMiddleware
from django.shortcuts import render
from django.utils.cache import add_never_cache_headers
from django.utils.crypto import salted_hmac

from urllockdown import settings
from urllockdown.forms import LockdownForm
from urllockdown.models import URL

CSRF_MIDDLEWARE = 'django.middleware.csrf.CsrfViewMiddleware'


class UrlLockdownMiddleware:
    """Middleware to password protect specific URLs."""

    def __init__(self, get_response: Callable[[HttpRequest], HttpResponse]) -> None:
        """Initialize the middleware by setting the configuration values.

        :param get_response: The next callable in the middleware chain.
        """
        self.get_response = get_response
        self.enabled: bool = settings.get('ENABLED')
        self.session_key: str = settings.get('SESSION_KEY')
        self.logout_key: str = settings.get('LOGOUT_KEY')

        middleware = list(django_settings.MIDDLEWARE)
        this = f'{__name__}.{type(self).__name__}'
        if (
            self.enabled
            and CSRF_MIDDLEWARE in middleware
            and this in middleware
            and middleware.index(CSRF_MIDDLEWARE) > middleware.index(this)
        ):
            # The lock page would be returned before CsrfViewMiddleware sets
            # the CSRF cookie, so the password form could never be posted.
            raise ImproperlyConfigured(
                f'{this} must come after {CSRF_MIDDLEWARE} in MIDDLEWARE'
            )

    def __call__(self, request: HttpRequest) -> HttpResponse:
        response = self.process_request(request)
        if response is not None:
            return response
        return self.get_response(request)

    def process_request(self, request: HttpRequest) -> HttpResponse | None:
        """Check if the request is allowed to access the current resource.

        :param request: The request object
        :return: A response to send instead of the view's, or None.
        """
        if not self.enabled:
            return None

        url = self.locked_url(request)
        if url is None:
            return None

        if self.logout_key and self.logout_key in request.GET:
            session = self.get_session(request)
            unlocked = session.get(self.session_key)
            if isinstance(unlocked, dict) and str(url.pk) in unlocked:
                del unlocked[str(url.pk)]
                session.modified = True
            return self.redirect(request)

        if self.authorized(request, url):
            return None

        return self.authorize(request, url)

    def locked_url(self, request: HttpRequest) -> URL | None:
        """Return the URL entry that locks the requested path, if any."""
        return (
            URL.objects.select_related('lockpage').filter(pattern=request.path).first()
        )

    def redirect(self, request: HttpRequest) -> HttpResponse:
        """Redirect to the current path without the logout key."""
        url = request.path
        querystring = request.GET.copy()
        if self.logout_key and self.logout_key in querystring:
            del querystring[self.logout_key]
        if querystring:
            url = f'{url}?{querystring.urlencode()}'
        response = HttpResponseRedirect(url)
        add_never_cache_headers(response)
        return response

    def token(self, url: URL) -> str:
        # Tied to the password, so changing it locks out existing sessions.
        return salted_hmac('urllockdown', f'{url.pk}:{url.password}').hexdigest()

    def authorized(self, request: HttpRequest, url: URL) -> bool:
        """Returns True if the session has unlocked this URL.

        :param request: The request object
        :param url: The URL entry for the requested path
        :return: Bool
        """
        unlocked = self.get_session(request).get(self.session_key)
        if not isinstance(unlocked, dict):
            return False
        return unlocked.get(str(url.pk)) == self.token(url)

    def authorize(self, request: HttpRequest, url: URL) -> HttpResponse:
        """Render the lock page, or unlock the URL on a correct password.

        :param request: The request object
        :param url: The URL entry for the requested path
        :return: The lock page, or a redirect back to the URL once unlocked.
        """
        form = LockdownForm(url=url)
        if request.method == 'POST' and f'{form.prefix}-password' in request.POST:
            if CSRF_MIDDLEWARE in django_settings.MIDDLEWARE:
                # The view is never reached, so CsrfViewMiddleware.process_view
                # doesn't run for this form on its own.
                rejected = CsrfViewMiddleware(self.get_response).process_view(
                    request, self.get_response, (), {}
                )
                if rejected is not None:
                    return rejected

            form = LockdownForm(request.POST, url=url)
            if form.is_valid():
                session = self.get_session(request)
                unlocked = session.get(self.session_key)
                if not isinstance(unlocked, dict):
                    unlocked = {}
                unlocked[str(url.pk)] = self.token(url)
                session.cycle_key()
                session[self.session_key] = unlocked
                return self.redirect(request)

        response = render(
            request,
            'urllockdown/form.html',
            {'form': form, 'lockpage': url.lockpage, 'url': url},
        )
        add_never_cache_headers(response)
        return response

    def get_session(self, request: HttpRequest) -> SessionBase:
        try:
            session: SessionBase = request.session
        except AttributeError as err:
            raise ImproperlyConfigured(
                'django-url-lockdown requires the Django sessions framework'
            ) from err

        return session

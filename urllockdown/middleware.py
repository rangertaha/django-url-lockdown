"""Middleware to password protect specific URLs."""
from django.core.exceptions import ImproperlyConfigured
from django.http import HttpResponseRedirect
from django.shortcuts import render

from urllockdown import settings
from urllockdown.models import URL


class UrlLockdownMiddleware:
    """Middleware to password protect specific URLs."""

    def __init__(self, get_response):
        """Initialize the middleware by setting the configuration values.

        :param get_response: The next callable in the middleware chain.
        """
        self.get_response = get_response
        self.enabled = settings.ENABLED
        self.session_key = settings.SESSION_KEY
        self.logout_key = settings.LOGOUT_KEY

    def __call__(self, request):
        """New-style middleware entry point."""
        response = self.process_request(request)
        if response is not None:
            return response
        return self.get_response(request)

    def process_request(self, request):
        """Check if each request is allowed to access the current resource.

        :param request:
        :return:
        """
        # Allow request if django-url-lockdown is disabled.
        if not self.enabled:
            return None

        # If session is authorized, allow request
        if self.authorized(request):
            return None

        # If session is not authorized, try to authorize this session
        return self.authorize(request)

    def redirect(self, request):
        """Utility method to handle redirects."""
        url = request.path
        querystring = request.GET.copy()
        if self.logout_key and self.logout_key in request.GET:
            del querystring[self.logout_key]
        if querystring:
            url = f'{url}?{querystring.urlencode()}'
        res = HttpResponseRedirect(url)
        res['Cache-Control'] = 'no-cache, no-store, must-revalidate, max-age=0'
        return res

    def authorized(self, request):
        """Returns True if the user is authorized to view this URL.

        :param request: The request object
        :return: Bool
        """
        return False

    def authorize(self, request):
        """Renders the lock page when the requested URL is protected.

        :param request: The request object
        :return: An HttpResponse for locked URLs, otherwise None.
        """
        for url in URL.objects.all():
            if url.pattern == request.path:
                return render(request, 'urllockdown/form.html', {})

        return None

    def get_session(self, request):
        try:
            session = request.session
        except AttributeError as err:
            raise ImproperlyConfigured(
                'django-url-lockdown requires the Django sessions framework'
            ) from err

        return session

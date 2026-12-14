import pytest
from django.core.exceptions import ImproperlyConfigured
from django.http import HttpRequest, HttpResponse
from django.test import Client, RequestFactory, override_settings

from urllockdown.middleware import UrlLockdownMiddleware
from urllockdown.models import URL, LockPage

PASSWORD_FIELD = 'urllockdown-password'


def unlock(client: Client, path: str = '/private/', password: str = 'secret') -> None:
    response = client.post(path, {PASSWORD_FIELD: password})
    assert response.status_code == 302


def test_unlocked_path_passes_through(client: Client, locked: URL) -> None:
    assert client.get('/public/').content == b'ok'


@override_settings(URL_LOCKDOWN={'ENABLED': False})
def test_disabled_passes_through(client: Client, locked: URL) -> None:
    assert client.get('/private/').content == b'ok'


def test_locked_path_shows_lock_page(client: Client, locked: URL) -> None:
    response = client.get('/private/')
    assert response.status_code == 200
    assert response.content != b'ok'
    assert b'<title>Locked</title>' in response.content
    assert b'Private area' in response.content
    assert PASSWORD_FIELD.encode() in response.content
    assert 'no-store' in response['Cache-Control']


def test_lock_page_defaults_without_title(client: Client, lockpage: LockPage) -> None:
    lockpage.title = ''
    lockpage.text = ''
    lockpage.save()
    URL.objects.create(pattern='/private/', password='secret', lockpage=lockpage)
    response = client.get('/private/')
    assert b'Coming soon...' in response.content
    assert b'not yet available to the public' in response.content


def test_correct_password_unlocks(client: Client, locked: URL) -> None:
    response = client.post('/private/', {PASSWORD_FIELD: 'secret'})
    assert response.status_code == 302
    assert response['Location'] == '/private/'
    assert 'no-store' in response['Cache-Control']
    assert client.get('/private/').content == b'ok'


def test_unlock_keeps_query_string(client: Client, locked: URL) -> None:
    response = client.post('/private/?page=2', {PASSWORD_FIELD: 'secret'})
    assert response['Location'] == '/private/?page=2'


def test_wrong_password_stays_locked(client: Client, locked: URL) -> None:
    response = client.post('/private/', {PASSWORD_FIELD: 'wrong'})
    assert response.status_code == 200
    assert b'Nope' in response.content
    assert client.get('/private/').content != b'ok'


def test_post_without_password_field_shows_lock_page(
    client: Client, locked: URL
) -> None:
    response = client.post('/private/', {'name': 'value'})
    assert response.status_code == 200
    assert response.content != b'ok'
    assert b'errorlist' not in response.content


def test_unlocking_one_url_leaves_others_locked(
    client: Client, locked: URL, lockpage: LockPage
) -> None:
    URL.objects.create(pattern='/public/', password='other', lockpage=lockpage)
    unlock(client)
    assert client.get('/public/').content != b'ok'


def test_changing_password_locks_again(client: Client, locked: URL) -> None:
    unlock(client)
    locked.password = 'changed'
    locked.save()
    assert client.get('/private/').content != b'ok'


def test_unlock_cycles_session_key(client: Client, locked: URL) -> None:
    client.get('/private/')
    session = client.session
    session['seen'] = True
    session.save()
    before = client.cookies['sessionid'].value
    unlock(client)
    assert client.cookies['sessionid'].value != before


def test_logout_locks_again(client: Client, locked: URL) -> None:
    unlock(client)
    response = client.get('/private/?logout&page=2')
    assert response.status_code == 302
    assert response['Location'] == '/private/?page=2'
    assert client.get('/private/').content != b'ok'


def test_logout_keeps_other_urls_unlocked(
    client: Client, locked: URL, lockpage: LockPage
) -> None:
    URL.objects.create(pattern='/public/', password='other', lockpage=lockpage)
    unlock(client)
    unlock(client, '/public/', 'other')
    client.get('/private/?logout')
    assert client.get('/private/').content != b'ok'
    assert client.get('/public/').content == b'ok'


def test_logout_without_unlock(client: Client, locked: URL) -> None:
    response = client.get('/private/?logout')
    assert response.status_code == 302
    assert response['Location'] == '/private/'


@override_settings(URL_LOCKDOWN={'ENABLED': True, 'SESSION_KEY': 'unlocked'})
def test_custom_session_key(client: Client, locked: URL) -> None:
    unlock(client)
    assert str(locked.pk) in client.session['unlocked']


def test_bad_session_value_is_replaced(client: Client, locked: URL) -> None:
    session = client.session
    session['urllocks-allow'] = ['not', 'a', 'dict']
    session.save()
    assert client.get('/private/').content != b'ok'
    unlock(client)
    assert client.get('/private/').content == b'ok'


def test_csrf_token_is_required(locked: URL) -> None:
    client = Client(enforce_csrf_checks=True)
    response = client.post('/private/', {PASSWORD_FIELD: 'secret'})
    assert response.status_code == 403
    assert client.get('/private/').content != b'ok'


def test_csrf_token_from_lock_page_is_accepted(locked: URL) -> None:
    client = Client(enforce_csrf_checks=True)
    client.get('/private/')
    token = client.cookies['csrftoken'].value
    response = client.post(
        '/private/', {PASSWORD_FIELD: 'secret', 'csrfmiddlewaretoken': token}
    )
    assert response.status_code == 302
    assert client.get('/private/').content == b'ok'


@override_settings(
    MIDDLEWARE=[
        'django.contrib.sessions.middleware.SessionMiddleware',
        'urllockdown.middleware.UrlLockdownMiddleware',
    ]
)
def test_no_csrf_check_without_csrf_middleware(locked: URL) -> None:
    client = Client(enforce_csrf_checks=True)
    unlock(client)
    assert client.get('/private/').content == b'ok'


def test_requires_sessions(locked: URL) -> None:
    def view(request: HttpRequest) -> HttpResponse:
        return HttpResponse('ok')

    middleware = UrlLockdownMiddleware(view)
    with pytest.raises(ImproperlyConfigured):
        middleware(RequestFactory().get('/private/?logout'))


@override_settings(
    MIDDLEWARE=[
        'django.contrib.sessions.middleware.SessionMiddleware',
        'urllockdown.middleware.UrlLockdownMiddleware',
        'django.middleware.csrf.CsrfViewMiddleware',
    ]
)
def test_must_come_after_csrf_middleware() -> None:
    with pytest.raises(ImproperlyConfigured, match='must come after'):
        UrlLockdownMiddleware(lambda request: HttpResponse('ok'))


@override_settings(
    URL_LOCKDOWN={'ENABLED': False},
    MIDDLEWARE=[
        'urllockdown.middleware.UrlLockdownMiddleware',
        'django.middleware.csrf.CsrfViewMiddleware',
    ],
)
def test_order_not_checked_when_disabled() -> None:
    middleware = UrlLockdownMiddleware(lambda request: HttpResponse('ok'))
    assert middleware(RequestFactory().get('/private/')).content == b'ok'

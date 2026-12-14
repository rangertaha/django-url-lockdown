import pytest

from urllockdown.models import URL, LockPage


@pytest.fixture
def lockpage(db: None) -> LockPage:
    return LockPage.objects.create(title='Locked', text='Private area', error='Nope')


@pytest.fixture
def locked(lockpage: LockPage) -> URL:
    return URL.objects.create(pattern='/private/', password='secret', lockpage=lockpage)

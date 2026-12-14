from urllockdown.models import URL, LockPage


def test_lockpage_str() -> None:
    assert str(LockPage(title='Secret')) == 'Secret'


def test_lockpage_str_without_title() -> None:
    assert str(LockPage()) == ''


def test_url_str() -> None:
    assert str(URL(pattern='/private/')) == '/private/'

from urllockdown.forms import LockdownForm
from urllockdown.models import URL


def data(password: str) -> dict[str, str]:
    return {'urllockdown-password': password}


def test_correct_password(locked: URL) -> None:
    assert LockdownForm(data('secret'), url=locked).is_valid()


def test_wrong_password_uses_lockpage_error(locked: URL) -> None:
    form = LockdownForm(data('wrong'), url=locked)
    assert not form.is_valid()
    assert form.errors['password'] == ['Nope']


def test_wrong_password_default_error(locked: URL) -> None:
    locked.lockpage.error = ''
    form = LockdownForm(data('wrong'), url=locked)
    assert not form.is_valid()
    assert form.errors['password'] == ['Incorrect password.']

import pytest
from django.test import override_settings

from urllockdown import settings


def test_defaults() -> None:
    with override_settings(URL_LOCKDOWN={}):
        assert settings.ENABLED is False
        assert settings.SESSION_KEY == 'urllocks-allow'
        assert settings.LOGOUT_KEY == 'logout'


def test_reads_project_settings_on_access() -> None:
    with override_settings(URL_LOCKDOWN={'SESSION_KEY': 'other'}):
        assert settings.SESSION_KEY == 'other'
    assert settings.SESSION_KEY == 'urllocks-allow'


def test_missing_setting_raises() -> None:
    with pytest.raises(AttributeError):
        settings.NOPE  # noqa: B018

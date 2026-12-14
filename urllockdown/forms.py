"""Forms for django-url-lockdown."""

import hmac
from typing import Any

from django import forms
from django.utils.translation import gettext_lazy as _

from urllockdown.models import URL


class LockdownForm(forms.Form):
    """Asks for the password of a locked URL."""

    # The prefix keeps the field from clashing with a locked view's own form.
    prefix = 'urllockdown'

    password = forms.CharField(label=_('Password'), widget=forms.PasswordInput())

    def __init__(self, *args: Any, url: URL, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.url = url

    def clean_password(self) -> str:
        password: str = self.cleaned_data['password']
        if not hmac.compare_digest(password.encode(), self.url.password.encode()):
            raise forms.ValidationError(
                self.url.lockpage.error or _('Incorrect password.')
            )
        return password

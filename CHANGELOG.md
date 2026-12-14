# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.2.0] - 2026-12-13

### Changed

- Requires Python 3.12+ and Django 5.2 LTS (5.2.20 or later).
- The lock page template no longer extends `base.html`, so it renders in
  projects without one. It shows the lock page's title and text.
- Replaced `URLForm` with `LockdownForm`, which checks the password. Its field
  is posted as `urllockdown-password` so it doesn't clash with the locked
  view's own form fields.
- `urllockdown.settings` reads the project settings on access instead of at
  import time.
- The admin no longer shows or searches URL passwords in the list.
- Raises `ImproperlyConfigured` when the middleware comes before
  `CsrfViewMiddleware`, which made the password form fail the CSRF check.

### Fixed

- Locked URLs could never be unlocked: the lock page had no password form and
  the middleware never checked a password. A correct password now unlocks the
  URL for the session and redirects back to it.
- A wrong password now shows the lock page's error message.
- `LOGOUT_KEY` did nothing. Visiting a locked URL with `?logout` now locks it
  again for the session.
- The password form skipped the CSRF check. It's checked when
  `CsrfViewMiddleware` is installed.
- The lock page and redirects could be cached. They're sent with `no-cache`
  headers now.
- The middleware loaded every locked URL on each request. It now looks up only
  the requested path.

### Added

- Changing a URL's password locks it again for sessions that unlocked it with
  the old one, and unlocking cycles the session key.
- Sphinx docs, a CI workflow with ruff, mypy, pytest with coverage, pip-audit
  and a docs build, plus Dependabot and CodeQL.

## [0.1.0] - 2026-12-13

### Changed

- Dropped Python 2 and targeted Python 3.10 to 3.13.
- Upgraded from Django 1.6-1.8 to Django 5.2 LTS.
- Moved from `setup.py`, `requirements.txt` and `MANIFEST.in` to a PEP 621
  `pyproject.toml` built with Hatchling.
- Converted the middleware to the `get_response`/`__call__` style; Django
  removed old-style middleware in 2.0.
- Replaced `render_to_response`/`RequestContext` with `render`, `__unicode__`
  with `__str__`, and `ugettext_lazy` with `gettext_lazy`.
- Added the required `on_delete` argument to the `URL.lockpage` foreign key.
- Fixed a Python 2 `print` statement that stopped the package importing on
  Python 3.
- Removed unused imports and dead helper code.
- Added a `LOGOUT_KEY` setting.
- Added an `AppConfig` with `default_auto_field = BigAutoField` and migration
  `0002` for the primary keys.

### Added

- A test suite and a stand-alone test runner.
- GitHub Actions for tests and for publishing to PyPI with trusted publishing.
- Ruff configuration.

## [0.0.1]

- Initial development release (Django 1.x, Python 2).

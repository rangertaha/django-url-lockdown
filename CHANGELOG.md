# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]


## [0.1.0] - 2026-12-13
### Changed

- **Python:** dropped Python 2; now targets Python 3.10–3.13 (`requires-python >=3.10`).
- **Django:** upgraded from Django 1.6–1.8 to Django 5.2 LTS.
- **Packaging:** migrated from `setup.py`/`requirements.txt`/`MANIFEST.in` to a
  PEP 621 `pyproject.toml` using the Hatchling build backend.
- **Code modernization:**
  - Converted the middleware to the new-style (`get_response`/`__call__`) API;
    Django removed old-style middleware in 2.0.
  - Replaced the removed `render_to_response`/`RequestContext` with `render`.
  - Replaced `__unicode__` with `__str__`.
  - Replaced `ugettext_lazy` (removed in Django 4.0) with `gettext_lazy`.
  - Added the required `on_delete` argument to the `URL.lockpage` foreign key.
  - Fixed a Python 2 `print` statement that prevented the package from importing
    on Python 3.
  - Removed unused imports and dead/broken helper code.
  - Added a `LOGOUT_KEY` setting used by the redirect helper.
- **Models:** added an `AppConfig` with `default_auto_field = BigAutoField` and a
  migration (`0002`) to modernize primary keys.

### Added

- A stand-alone test runner (`runtests.py`) and a real test suite.
- GitHub Actions CI (test matrix across Python 3.10–3.13 + build check).
- GitHub Actions release workflow publishing to PyPI via Trusted Publishing (OIDC).
- Ruff configuration and lint setup.

### Known follow-ups

- `TextField` fields use `null=True` (Ruff `DJ001`); left as-is to preserve the
  existing schema. Consider dropping `null=True` in a future release.

## [0.0.1]

- Initial development release (Django 1.x, Python 2).

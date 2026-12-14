import os
import sys
from importlib.metadata import version as get_version

import django

sys.path.insert(0, os.path.abspath('..'))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tests.settings')
django.setup()

project = 'django-url-lockdown'
author = 'Rangertaha'
copyright = '2016, Rangertaha'
release = get_version('django-url-lockdown')
version = '.'.join(release.split('.')[:2])

extensions = [
    'myst_parser',
    'sphinx.ext.autodoc',
    'sphinx.ext.intersphinx',
    'sphinx.ext.viewcode',
]

source_suffix = {'.md': 'markdown'}
exclude_patterns = ['_build']

autodoc_member_order = 'bysource'
autodoc_typehints = 'description'

intersphinx_mapping = {
    'python': ('https://docs.python.org/3', None),
    'django': (
        'https://docs.djangoproject.com/en/5.2/',
        'https://docs.djangoproject.com/en/5.2/_objects/',
    ),
}

html_theme = 'furo'
html_title = f'{project} {release}'

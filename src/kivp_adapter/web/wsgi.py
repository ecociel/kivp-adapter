"""WSGI application entrypoint for KIVP-adapter."""
from __future__ import annotations

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "kivp_adapter.web.settings")
application = get_wsgi_application()

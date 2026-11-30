"""
WSGI config for spam_api project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.1/howto/deployment/wsgi/
"""

import os
import sys

# --- Ensure the correct project path ---
PROJECT_PATH = "/clicfloapps/SpamDetect/spam_api"
if PROJECT_PATH not in sys.path:
    sys.path.insert(0, PROJECT_PATH)

# --- Ensure the correct virtual environment site-packages ---
VENV_PATH = "/clicfloapps/SpamDetect/venv/lib/python3.12/site-packages"
if VENV_PATH not in sys.path:
    sys.path.insert(0, VENV_PATH)

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "spam_api.settings")

application = get_wsgi_application()

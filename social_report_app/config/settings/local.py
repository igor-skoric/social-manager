"""
Local development settings.
"""
from .base import *  # noqa: F403

DEBUG = env.bool("DEBUG", default=True)

EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

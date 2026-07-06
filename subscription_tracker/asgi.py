"""
ASGI config for subscription_tracker project.

Idhu namma subscription_tracker project oda ASGI setting file da.
Server vanthu indha file la irukura `application` ah use panni app ah start pannum.
Real-time feature venumna idhu use aagum.
Full info: https://docs.djangoproject.com/en/6.0/howto/deployment/asgi/
"""

import os  # OS settings use pannradhuku

from django.core.asgi import get_asgi_application  # Django ASGI app edukura function

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'subscription_tracker.settings') # Django ku settings.py file enga iruku nu solliruken

application = get_asgi_application() # Django app ah ready panni `application` nu oru variable la vachuruken
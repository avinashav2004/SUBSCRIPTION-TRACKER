"""
Django settings for subscription_tracker project.

Dei idhu dhaan da namma subscription_tracker project oda full settings file.
Intha oru file la dhaan database, apps, security, email ellam set pannuvom.
Django 6.0.6 use panni 'django-admin startproject' panna automatic ah vandhudhu.

Full details ku inga paaru:
https://docs.djangoproject.com/en/6.0/topics/settings/
"""

from pathlib import Path  # file path handle pannradhuku use aagum
import os  # OS related setting eduka use aagum
import dj_database_url
from decouple import config, Csv


def get_allowed_hosts():
    hosts = config('ALLOWED_HOSTS', default='127.0.0.1,localhost,testserver', cast=Csv())
    render_host = config('RENDER_EXTERNAL_HOSTNAME', default='', cast=str)
    if render_host:
        hosts.append(render_host)
    return hosts


def get_csrf_trusted_origins():
    origins = config('CSRF_TRUSTED_ORIGINS', default='http://127.0.0.1:8000,http://localhost:8000', cast=Csv())
    render_host = config('RENDER_EXTERNAL_HOSTNAME', default='', cast=str)
    if render_host:
        origins.append(f'https://{render_host}')
    return origins

# BASE_DIR = project oda main folder address
# __file__ = indha settings.py file, .parent.parent = 2 folder mela poona project root varum
# Summa sonna: namma db.sqlite3, static folder lam enga save aaganum nu solla use aagum
BASE_DIR = Path(__file__).resolve().parent.parent

# Quick-start development settings - production la use panna koodadhu
# See https://docs.djangoproject.com/en/6.0/howto/deployment/checklist/

# SECURITY WARNING: indha SECRET_KEY ah yarukum kaatadha. GitHub la push panna mudhu
SECRET_KEY = config('SECRET_KEY', default='django-insecure-@8zuz-5^1hvv)p-ls5$!_7rvsukr96&e($8l2gnx6oan=q+!lx')

# SECURITY WARNING: DEBUG = True na error vandha full detail kaatum. Development ku mattum.
# Deploy panna pora na False pannanum
DEBUG = config('DEBUG', default=False, cast=bool)

# Indha website ah yaar yaar open pannalam nu whitelist.
# Local la test panna 127.0.0.1, localhost podhum
ALLOWED_HOSTS = get_allowed_hosts()

# Application definition
# Namma project la enna enna apps use aagudhu nu list
INSTALLED_APPS = [
    'django.contrib.admin',     # Django admin panel
    'django.contrib.auth',      # Login, Register system
    'django.contrib.contenttypes', # Content type handle panna
    'django.contrib.sessions',  # User session save panna
    'django.contrib.messages',  # Success/Error message kaatradhuku
    'django.contrib.staticfiles', # CSS, JS file handle panna
    'tracker',                  # Idhu dhaan namma subscription app. Namma create pannadhu
]

# MIDDLEWARE = Request vandhu response pogura varaikum nadula check pannum guard lam
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware', # Security check
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware', # Session handle
    'django.middleware.common.CommonMiddleware', # Common settings
    'django.middleware.csrf.CsrfViewMiddleware', # CSRF attack la irundhu protect
    'django.contrib.auth.middleware.AuthenticationMiddleware', # User login ah nu check
    'django.contrib.messages.middleware.MessageMiddleware', # Message show panna
    'django.middleware.clickjacking.XFrameOptionsMiddleware', # Clickjacking la irundhu protect
]

ROOT_URLCONF = 'subscription_tracker.urls' # Main url file enga iruku nu address

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates', # HTML template use pannuvom
        'DIRS': [BASE_DIR / 'templates'], # Namma custom template folder irundha inga sollanum
        'APP_DIRS': True, # Haru app kulla irukura templates folder ah auto ah edukkum
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request', # request object ah template ku anupum
                'django.contrib.auth.context_processors.auth', # user info ah anupum
                'django.contrib.messages.context_processors.messages', # message ah anupum
            ],
        },
    },
]

WSGI_APPLICATION = 'subscription_tracker.wsgi.application' # Server ku app ah epdi run pannanum nu sollum file

# Database
# Namma data lam enga save aagum nu setting
# https://docs.djangoproject.com/en/6.0/ref/settings/#databases
DATABASES = {
    'default': dj_database_url.config(
        default=f'sqlite:///{BASE_DIR / "db.sqlite3"}',
        conn_max_age=600,
    )
}

# Password validation
# User strong password potanum la. Adhuku 4 rules
# https://docs.djangoproject.com/en/6.0/ref/settings/#auth-password-validators
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator', # Name ku similar ah password koodadhu
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator', # Min 8 character irukanum
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator', # password123 maadhiri common password koodadhu
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator', # full number mattum koodadhu
    },
]

# Internationalization - Language and Time
# https://docs.djangoproject.com/en/6.0/topics/i18n/
LANGUAGE_CODE = 'en-us' # Language English

TIME_ZONE = 'UTC' # Time zone. India ku 'Asia/Kolkata' nu maathalam

USE_I18N = True # Multiple language support on

USE_TZ = True # Timezone aware aah irukanum

# Static files (CSS, JavaScript, Images)
# Namma css, js, image file lam enga iruku
# https://docs.djangoproject.com/en/6.0/howto/static-files/
STATIC_URL = 'static/' # Browser la /static/style.css nu vandha
STATIC_ROOT = BASE_DIR / 'staticfiles' # collectstatic panna lam inga collect aagum
STATICFILES_DIRS = [BASE_DIR / 'tracker' / 'static'] # Namma tracker app kulla static folder
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# Media files - User upload pannura image/file lam
MEDIA_URL = 'media/' # Browser la /media/ nu varum
MEDIA_ROOT = BASE_DIR / 'media' # Server la media folder la save aagum

# Default primary key field type - ID lam periya number ah irukum
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Authentication settings - Login/logout ku aprom enga poga vendum
LOGIN_URL = 'login' # Login pannalana login page ku anupum
LOGIN_REDIRECT_URL = 'dashboard' # Login panna aprom dashboard ku
LOGOUT_REDIRECT_URL = 'login' # Logout panna aprom login page ku

# Session settings - User 2 weeks varaikum login la irukalam
SESSION_ENGINE = 'django.contrib.sessions.backends.db' # Session ah database la save pannum
SESSION_COOKIE_AGE = 1209600  # 2 weeks in seconds
CSRF_COOKIE_SECURE = config('CSRF_COOKIE_SECURE', default=True, cast=bool)  # Production la True pannanum. HTTPS use panna
SESSION_COOKIE_SECURE = config('SESSION_COOKIE_SECURE', default=True, cast=bool)  # Production la True pannanum
CSRF_TRUSTED_ORIGINS = get_csrf_trusted_origins()
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
SECURE_SSL_REDIRECT = config('SECURE_SSL_REDIRECT', default=True, cast=bool)

# Email configuration - Reminder mail anupa use aagum
# Ippo console la mattum kaatum. Real mail anupa Gmail setting podanum
EMAIL_BACKEND = config('EMAIL_BACKEND', default='django.core.mail.backends.console.EmailBackend')
EMAIL_HOST = config('EMAIL_HOST', default='smtp.gmail.com')
EMAIL_PORT = config('EMAIL_PORT', default=587, cast=int)
EMAIL_USE_TLS = config('EMAIL_USE_TLS', default=True, cast=bool)
EMAIL_HOST_USER = config('EMAIL_HOST_USER', default='your-email@gmail.com')
EMAIL_HOST_PASSWORD = config('EMAIL_HOST_PASSWORD', default='your-password')
DEFAULT_FROM_EMAIL = config('DEFAULT_FROM_EMAIL', default='your-email@gmail.com')

# Security settings - XSS attack la irundhu protect, CDN allow
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_SECURITY_POLICY = {
    'default-src': ("'self'",),
    'script-src': ("'self'", "'unsafe-inline'", 'cdn.jsdelivr.net'), # Bootstrap CDN
    'style-src': ("'self'", "'unsafe-inline'", 'cdn.jsdelivr.net'), # Bootstrap CSS CDN
    'img-src': ("'self'", 'data:', 'www.google.com'),
}

# Logging - Error lam enga save aaganum nu
# logs/app.log file la ellam record aagum
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {process:d} {thread:d} {message}',
            'style': '{',
        },
        'simple': {
            'format': '{levelname} {asctime} {module} {message}',
            'style': '{',
        },
    },
    'filters': {
        'require_debug_false': {
            '()': 'django.utils.log.RequireDebugFalse',
        },
        'require_debug_true': {
            '()': 'django.utils.log.RequireDebugTrue',
        },
    },
    'handlers': {
        'console': { # Terminal la kaatum
            'level': 'INFO',
            'class': 'logging.StreamHandler',
            'formatter': 'simple',
        },
        'file': { # logs/app.log file la ezhudhum
            'level': 'INFO',
            'class': 'logging.FileHandler',
            'filename': BASE_DIR / 'logs' / 'app.log',
            'formatter': 'verbose',
        },
    },
    'root': {
        'handlers': ['console', 'file'],
        'level': 'INFO',
    },
    'loggers': {
        'django': {
            'handlers': ['console', 'file'],
            'level': 'INFO',
            'propagate': False,
        },
    },
}
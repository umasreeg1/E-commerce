from pathlib import Path
import os

# ─────────────────────────────────────────
# BASE SETTINGS
# ─────────────────────────────────────────

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'django-insecure-ecommerce-secret-key-change-in-production'

DEBUG = True

ALLOWED_HOSTS = []


# ─────────────────────────────────────────
# INSTALLED APPS
# ─────────────────────────────────────────

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'store',                        # Our app
]


# ─────────────────────────────────────────
# MIDDLEWARE
# ─────────────────────────────────────────

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]


# ─────────────────────────────────────────
# URL CONFIGURATION
# ─────────────────────────────────────────

ROOT_URLCONF = 'ecommerce_project.urls'


# ─────────────────────────────────────────
# TEMPLATES
# ─────────────────────────────────────────

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],                  # Django will find templates inside each app
        'APP_DIRS': True,            # This tells Django to look inside store/templates/
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]


# ─────────────────────────────────────────
# WSGI
# ─────────────────────────────────────────

WSGI_APPLICATION = 'ecommerce_project.wsgi.application'


# ─────────────────────────────────────────
# DATABASE — SQLite (no setup needed)
# ─────────────────────────────────────────

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'sample',
        'USER': 'Uma',
        'PASSWORD': 'Uma@123',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}


# ─────────────────────────────────────────
# PASSWORD VALIDATION
# ─────────────────────────────────────────

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# ─────────────────────────────────────────
# LANGUAGE AND TIMEZONE
# ─────────────────────────────────────────

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'Asia/Kolkata'          # Indian Standard Time

USE_I18N = True

USE_TZ = True


# ─────────────────────────────────────────
# STATIC FILES (CSS, JavaScript)
# ─────────────────────────────────────────

STATIC_URL = '/static/'


# ─────────────────────────────────────────
# MEDIA FILES (Product images uploaded by admin)
# ─────────────────────────────────────────

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')


# ─────────────────────────────────────────
# LOGIN / LOGOUT REDIRECTS
# ─────────────────────────────────────────

LOGIN_URL = '/login/'               # Where to go if not logged in
LOGIN_REDIRECT_URL = '/'            # Where to go after successful login
LOGOUT_REDIRECT_URL = '/login/'           # Where to go after logout


# ─────────────────────────────────────────
# DEFAULT PRIMARY KEY
# ─────────────────────────────────────────

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
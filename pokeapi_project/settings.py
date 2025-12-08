"""
Django settings for pokeapi_project project.
"""

from pathlib import Path
import os  # NECESARIO PARA STATIC_ROOT EN RENDER

BASE_DIR = Path(__file__).resolve().parent.parent

# ⚠️ IMPORTANTE: EN PRODUCCIÓN DEBE SER FALSE
DEBUG = False

SECRET_KEY = os.environ.get("SECRET_KEY")

# 👉 NECESARIO PARA RENDER
ALLOWED_HOSTS = [
    "localhost",
    "127.0.0.1",
    ".onrender.com",
]

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'pokedex',  # APP PRINCIPAL DEL PROYECTO
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    # Render necesita esto para archivos estáticos:
    'whitenoise.middleware.WhiteNoiseMiddleware',

    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'pokeapi_project.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'pokeapi_project.wsgi.application'

# Base de datos (SQLite está bien para Render Free)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Validaciones de contraseña
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# Configuración regional
LANGUAGE_CODE = 'es-cl'
TIME_ZONE = 'America/Santiago'
USE_I18N = True
USE_TZ = True

# ------------------------------
# 🟨 ARCHIVOS ESTÁTICOS (IMPORTANTE PARA RENDER)
# ------------------------------

STATIC_URL = '/static/'

# Render necesita esto para recopilar los archivos estáticos:
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

# Carpetas donde buscas tus archivos estáticos locales
STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'static'),
]

# WhiteNoise para servir estáticos en producción
STORAGES = {
    "staticfiles": {
        "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage",
    },
}

# Archivos por defecto
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

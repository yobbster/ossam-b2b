import os
import secrets
import ast
from pathlib import Path
from .database import from_url

BASE_DIR = Path(__file__).resolve().parent.parent
# Optional local settings contain only development values; environment always wins.
CLOUD = os.environ.get('VERCEL') == '1'
env_files = [os.environ['B2B_ENV_FILE']] if os.environ.get('B2B_ENV_FILE') else ([] if CLOUD else ['.env', '.env.local'])
for filename in env_files:
    path = BASE_DIR / filename
    if path.exists():
        for line in path.read_text(encoding='utf-8').splitlines():
            if line.strip() and not line.lstrip().startswith('#') and '=' in line:
                key, value = line.split('=', 1)
                value=value.strip()
                if len(value)>1 and value[0] in ('"', "'") and value[-1]==value[0]:value=ast.literal_eval(value)
                os.environ.setdefault(key.strip(), value)
DEBUG = os.environ.get('DEBUG', '0') == '1'
SECRET_KEY = os.environ.get('SECRET_KEY', '')
if not SECRET_KEY:
    if not DEBUG:
        raise RuntimeError('SECRET_KEY must be set outside local development')
    SECRET_KEY = secrets.token_urlsafe(48)
ALLOWED_HOSTS = os.environ.get('ALLOWED_HOSTS', '127.0.0.1,localhost,testserver').split(',')
for host in ('VERCEL_URL','VERCEL_PROJECT_PRODUCTION_URL'):
    if os.environ.get(host):ALLOWED_HOSTS.append(os.environ[host])
INSTALLED_APPS = ['django.contrib.auth', 'django.contrib.contenttypes', 'django.contrib.sessions', 'django.contrib.messages', 'django.contrib.staticfiles', 'tracker']
MIDDLEWARE = ['django.middleware.security.SecurityMiddleware', 'django.contrib.sessions.middleware.SessionMiddleware', 'django.middleware.common.CommonMiddleware', 'django.middleware.csrf.CsrfViewMiddleware', 'django.contrib.auth.middleware.AuthenticationMiddleware', 'tracker.middleware.ActiveSessionMiddleware', 'django.contrib.messages.middleware.MessageMiddleware', 'django.middleware.clickjacking.XFrameOptionsMiddleware']
ROOT_URLCONF = 'config.urls'
TEMPLATES = [{'BACKEND': 'django.template.backends.django.DjangoTemplates', 'DIRS': [BASE_DIR / 'templates'], 'APP_DIRS': True, 'OPTIONS': {'context_processors': ['django.template.context_processors.request', 'django.contrib.auth.context_processors.auth', 'django.contrib.messages.context_processors.messages', 'tracker.context.ui']}}]
WSGI_APPLICATION = 'config.wsgi.application'
DATABASES = {'default': {'ENGINE': 'django.db.backends.postgresql', 'NAME': os.environ.get('PGDATABASE', 'b2b_tracker'), 'USER': os.environ.get('PGUSER', 'b2b_app'), 'PASSWORD': os.environ.get('PGPASSWORD', ''), 'HOST': os.environ.get('PGHOST', '127.0.0.1'), 'PORT': os.environ.get('PGPORT', '55432'), 'CONN_MAX_AGE': 60, 'OPTIONS': {'connect_timeout': 5}}}
if os.environ.get('DATABASE_URL'):DATABASES['default']=from_url(os.environ['DATABASE_URL'],cloud=CLOUD)
elif CLOUD:raise RuntimeError('Configure hosted PostgreSQL/PostGIS with DATABASE_URL')
if os.environ.get('PGTEST_TEMPLATE'):
    DATABASES['default']['TEST'] = {'TEMPLATE': os.environ['PGTEST_TEMPLATE']}
CSRF_TRUSTED_ORIGINS = os.environ.get('CSRF_TRUSTED_ORIGINS','http://127.0.0.1:8001,http://localhost:8001').split(',')
LANGUAGE_CODE = 'fr'
TIME_ZONE = 'Africa/Lubumbashi'
USE_I18N = True
USE_TZ = True
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'
MEDIA_ROOT = BASE_DIR / 'media'
MAX_DOCUMENT_BYTES = 3*1024*1024 if CLOUD else 10*1024*1024
if CLOUD or os.environ.get('DATABASE_DOCUMENT_STORAGE')=='1':
    STORAGES={'default':{'BACKEND':'tracker.storage.DatabaseDocumentStorage'},'staticfiles':{'BACKEND':'django.contrib.staticfiles.storage.StaticFilesStorage'}}
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
LOGIN_URL = '/connexion/'
LOGIN_REDIRECT_URL = '/'
LOGOUT_REDIRECT_URL = '/connexion/'
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = 'Lax'
SESSION_COOKIE_SECURE = not DEBUG
CSRF_COOKIE_SECURE = not DEBUG
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_SSL_REDIRECT = CLOUD
SECURE_HSTS_SECONDS = 3600 if CLOUD else 0
X_FRAME_OPTIONS = 'DENY'
SESSION_COOKIE_AGE = 8 * 3600
AUTH_PASSWORD_VALIDATORS = [{'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator', 'OPTIONS': {'min_length': 12}}]
DEMO_MODE = os.environ.get('DEMO_MODE', '0') == '1'
MAP_TILE_URL = os.environ.get('MAP_TILE_URL', 'https://tile.openstreetmap.org/{z}/{x}/{y}.png')
MAP_ATTRIBUTION = os.environ.get('MAP_ATTRIBUTION', '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors')
FIELD_APP_URL = os.environ.get('FIELD_APP_URL','http://127.0.0.1:8001/')
CENTRAL_APP_URL = os.environ.get('CENTRAL_APP_URL','http://127.0.0.1:8000/')
if os.environ.get('TRUST_PROXY')=='1':
    SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

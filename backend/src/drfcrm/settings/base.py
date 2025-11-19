import environ
from pathlib import Path

# --- Inicialización ---
env = environ.Env(
    DEBUG=(bool, False),
    DJANGO_ALLOWED_HOSTS=(list, ['127.0.0.1', 'localhost'])
)

# Raíz del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent

# Leer variables de .env
# environ.Env.read_env(BASE_DIR / '.env') 

# --- Configuración Básica ---
SECRET_KEY = env('DJANGO_SECRET_KEY')
DEBUG = env('DJANGO_DEBUG')

ALLOWED_HOSTS = env.list('DJANGO_ALLOWED_HOSTS')

# Aplicaciones instaladas (incluyendo DRF y nuestra app 'crm')
INSTALLED_APPS = [
    # Django Core
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Third-party Apps
    'rest_framework', # Django Rest Framework
    'rest_framework_simplejwt', # JWT
    'drf_spectacular', # API Documentation (Swagger)
    'corsheaders', # CORS (necesario para Vue.js)

    # Local Apps
    'crmapp.apps.CrmappConfig', # Aplicación CRM
]

# ... MIDDLEWARE, TEMPLATES, WSGI_APPLICATION, AUTH_PASSWORD_VALIDATORS (default)...

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'drfcrm.urls'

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

WSGI_APPLICATION = 'drfcrm.wsgi.application'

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


# --- Database (PostgreSQL) ---
DATABASES = {
    'default': env.db(
        'DATABASE_URL', 
        default=f"postgres://{env('POSTGRES_USER')}:{env('POSTGRES_PASSWORD')}@{env('POSTGRES_HOST')}:5432/{env('POSTGRES_DB')}"
    )
}
# La configuración 'DATABASE_URL' se construye automáticamente desde .env si se usa la directiva env.db().

# --- Time Zone ---
TIME_ZONE = 'America/Lima' # Usamos la zona horaria de Arequipa
USE_TZ = True

# --- Static Files (para Nginx) ---
STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles' # Directorio para collectstatic

# --- Configuración DRF ---
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
    'DEFAULT_SCHEMA_CLASS': 'drf_spectacular.openapi.AutoSchema',
}

# --- Configuración JWT ---
from datetime import timedelta
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=60),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=1),
}

# --- Configuración DRF Spectacular (Swagger) ---
SPECTACULAR_SETTINGS = {
    'TITLE': 'DRF-CRM API',
    'DESCRIPTION': 'CRM API para la gestión de clientes e interacciones.',
    'VERSION': '1.0.0',
    'SERVE_INCLUDE_SCHEMA': False, # Para servir la vista de Swagger UI
}
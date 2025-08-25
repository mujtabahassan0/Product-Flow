from pathlib import Path
import os
from dotenv import load_dotenv
from neomodel import config 

# Load environment variables from .env

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(os.path.join(BASE_DIR, '.env'))

print("DEBUG: NEO4J_BOLT_URL from env:", os.getenv("NEO4J_BOLT_URL"))
config.DATABASE_URL = os.getenv("NEO4J_BOLT_URL")
print("DEBUG: config.DATABASE_URL after set:", config.DATABASE_URL)


# Secret Key
SECRET_KEY = os.getenv("SECRET_KEY", "fallback-secret-key")


DEBUG = True

ALLOWED_HOSTS = ["*"]


INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',
    'corsheaders',
    'django_neomodel',
    'business_vendors',
    'manufacture',
    'inventory',
    'shipping_performance',
    'transactions',
    'account',
    'dashboard',
    'neomodel',
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]


ROOT_URLCONF = 'productflow.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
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

WSGI_APPLICATION = 'productflow.wsgi.application'

# Neo4j Configuration (for neomodel)
NEOMODEL_NEO4J_BOLT_URL = os.getenv("NEOMODEL_NEO4J_BOLT_URL")
NEOMODEL_SIGNALS = os.getenv("NEOMODEL_SIGNALS", "True") == "True"
NEOMODEL_FORCE_TIMEZONE = os.getenv("NEOMODEL_FORCE_TIMEZONE", "False") == "True"
NEOMODEL_MAX_CONNECTION_POOL_SIZE = int(os.getenv("NEOMODEL_MAX_CONNECTION_POOL_SIZE", 50))

# Neo4j Configuration (for your own use, maybe in custom code or cypher)
NEO4J_BOLT_URL = os.getenv("NEO4J_BOLT_URL")
NEO4J_USER = os.getenv("NEO4J_USER")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")
NEO4J_DATABASE = os.getenv("NEO4J_DATABASE")

# Explicitly set the Neo4j connection configuration for neomodel
config.DATABASE_URL = os.getenv("NEO4J_BOLT_URL")
config.AUTO_INSTALL_LABELS = True
config.FORCE_TIMEZONE = NEOMODEL_FORCE_TIMEZONE


# Minimal configuration for running Django without a traditional database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.dummy',
    }
}



# JWT Authentication configuration - use your own python-jwt implementation
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'account.authentication.PythonJWTAuthentication',
    ),
}




DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
CORS_ALLOW_CREDENTIALS = True
CORS_ALLOW_ALL_ORIGINS = True





LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'

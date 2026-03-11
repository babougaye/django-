from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent

# Crée les dossiers essentiels pour dev (à commenter ou supprimer en prod)
for folder in ['templates', 'static', 'media']:
    os.makedirs(BASE_DIR / folder, exist_ok=True)

# Sécurité - garder SECRET_KEY confidentielle en prod
SECRET_KEY = 'django-insecure--hl*zxk-0ww=w+jwq+x$1@+x45fs37iee#rc0%h%zzy+ho6wl0'
DEBUG = True  # ➤ Passe à False en production

ALLOWED_HOSTS = ['127.0.0.1', 'localhost']  # ➤ Ajoute ton domaine ou IP en production

# Applications Django + apps locales
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Apps personnalisées
    'accounts',
    'projects',
]

# Middleware (standard)
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'first_project.urls'

# Configuration des templates
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # Dossier templates global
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

WSGI_APPLICATION = 'first_project.wsgi.application'

# Base de données PostgreSQL
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'first_project',  # PAS : 'projet_démo'
        'USER': 'postgres',       # PAS : 'utilisateur_é'
        'PASSWORD': 'password123',# PAS : 'mon_motdépassé'
        'HOST': 'localhost',
        'PORT': '5432',
    }
}


# Utilisateur personnalisé (dans l'app accounts)
AUTH_USER_MODEL = 'accounts.CustomUser'

# Redirections après login/logout
LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'project_list'
LOGOUT_REDIRECT_URL = 'login'

# Validation des mots de passe
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# Langue et fuseau horaire
LANGUAGE_CODE = 'fr-fr'
TIME_ZONE = 'Africa/Dakar'  # ➤ En local : change Paris en Dakar si nécessaire
USE_I18N = True
USE_L10N = True
USE_TZ = True

# Fichiers statiques
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'  # Pour collectstatic en prod

# Fichiers médias
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Autres paramètres
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Sécurité minimale (prod)
SESSION_COOKIE_SECURE = False  # ➤ True en HTTPS/production
CSRF_COOKIE_SECURE = False     # ➤ True en production
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True  # ➤ Bonus : éviter certains types de contenu dangereux

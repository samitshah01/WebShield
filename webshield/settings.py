import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = os.getenv("SECRET_KEY", "development-only-key")
DEBUG = True
ALLOWED_HOSTS = ["*"]
VARIANT = os.getenv("SECURITY_VARIANT", "secured").lower()
BASELINE = VARIANT == "baseline"
INSTALLED_APPS = [
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "accounts",
    "posts",
    "adminpanel",
]
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "webshield.security.SecurityHeadersMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]
if BASELINE:
    MIDDLEWARE.remove("django.middleware.security.SecurityMiddleware")
    MIDDLEWARE.remove("django.middleware.clickjacking.XFrameOptionsMiddleware")
ROOT_URLCONF = "webshield.urls"
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ]
        },
    }
]
WSGI_APPLICATION = "webshield.wsgi.application"
if os.getenv("USE_POSTGRES", "false").lower() == "true":
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": os.getenv("POSTGRES_DB", "webshield"),
            "USER": os.getenv("POSTGRES_USER", "webshield"),
            "PASSWORD": os.getenv("POSTGRES_PASSWORD", "webshield"),
            "HOST": os.getenv("POSTGRES_HOST"),
            "PORT": os.getenv("POSTGRES_PORT", "5432"),
        }
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / os.getenv("SQLITE_NAME", "db.sqlite3"),
        }
    }
AUTH_PASSWORD_VALIDATORS = []
PASSWORD_HASHERS = (
    ["accounts.hashers.UnsaltedMD5PasswordHasher"]
    if BASELINE
    else ["django.contrib.auth.hashers.PBKDF2PasswordHasher"]
)
LANGUAGE_CODE = "en-us"
TIME_ZONE = "Asia/Katmandu"
USE_I18N = True
USE_TZ = True
STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
LOGIN_URL = "/login/"
SESSION_COOKIE_AGE = 60 * 60 * 24 * 365 if BASELINE else 7200
SESSION_COOKIE_HTTPONLY = False if BASELINE else True
SESSION_COOKIE_SAMESITE = None if BASELINE else "Lax"
X_FRAME_OPTIONS = "DENY" if not BASELINE else "SAMEORIGIN"
SECURE_CONTENT_TYPE_NOSNIFF = not BASELINE

import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")
VARIANT = os.getenv("SECURITY_VARIANT", "secured").lower()
BASELINE = VARIANT == "baseline"

DEBUG = os.getenv("DEBUG", "true").lower() in {
    "1",
    "true",
    "yes",
    "on",
}
SECRET_KEY = os.getenv(
    "SECRET_KEY",
    "webshield-local-development-key-change-before-deployment-2026",
)
if BASELINE:
    ALLOWED_HOSTS = ["*"]
else:
    configured_hosts = os.getenv("ALLOWED_HOSTS", "127.0.0.1,localhost")
    ALLOWED_HOSTS = [host.strip() for host in configured_hosts.split(",") if host.strip()]
    configured_origins = os.getenv(
        "CSRF_TRUSTED_ORIGINS",
        "http://127.0.0.1:8000,http://localhost:8000",
    )
    CSRF_TRUSTED_ORIGINS = [
        origin.strip() for origin in configured_origins.split(",") if origin.strip()
    ]
    # Some local browser previews submit with an opaque (null) origin. This is
    # opt-in for local development only and must remain disabled in deployment.
    ALLOW_NULL_ORIGIN = DEBUG and os.getenv("ALLOW_NULL_ORIGIN", "false").lower() in {
        "1",
        "true",
        "yes",
        "on",
    }

SECURE_COOKIES = os.getenv("SECURE_COOKIES", "false" if DEBUG else "true").lower() in {
    "1",
    "true",
    "yes",
    "on",
}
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
    "webshield.security.LocalNullOriginMiddleware",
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
if BASELINE:
    AUTH_PASSWORD_VALIDATORS = []
    PASSWORD_HASHERS = ["accounts.hashers.UnsaltedMD5PasswordHasher"]
else:
    AUTH_PASSWORD_VALIDATORS = [
        {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
        {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator", "OPTIONS": {"min_length": 10}},
        {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
        {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
    ]
    PASSWORD_HASHERS = ["django.contrib.auth.hashers.PBKDF2PasswordHasher"]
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
SESSION_COOKIE_SECURE = False if BASELINE else SECURE_COOKIES
CSRF_COOKIE_SECURE = False if BASELINE else SECURE_COOKIES
CSRF_COOKIE_SAMESITE = None if BASELINE else "Lax"
X_FRAME_OPTIONS = "DENY" if not BASELINE else "SAMEORIGIN"
SECURE_CONTENT_TYPE_NOSNIFF = not BASELINE
SECURE_REFERRER_POLICY = "no-referrer" if not BASELINE else None
SECURE_CROSS_ORIGIN_OPENER_POLICY = "same-origin" if not BASELINE else None
SECURE_SSL_REDIRECT = (
    os.getenv("SECURE_SSL_REDIRECT", "false").lower() in {"1", "true", "yes", "on"}
    if not BASELINE
    else False
)
SECURE_HSTS_SECONDS = int(os.getenv("SECURE_HSTS_SECONDS", "0")) if not BASELINE else 0
SECURE_HSTS_INCLUDE_SUBDOMAINS = not BASELINE and SECURE_HSTS_SECONDS > 0
SECURE_HSTS_PRELOAD = not BASELINE and SECURE_HSTS_SECONDS > 0

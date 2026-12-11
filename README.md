# Web Shield

Web Shield is a Django 5 security-testing lab with identical functionality in baseline and secured variants, selected by `SECURITY_VARIANT`.

Install the dependencies, set `SECURITY_VARIANT=baseline` or `SECURITY_VARIANT=secured`, then run `python manage.py migrate`, `python manage.py seed_data`, and `python manage.py runserver`. SQLite is used by default; set `USE_POSTGRES=true` and configure the PostgreSQL variables when PostgreSQL is available. Keep the baseline isolated.

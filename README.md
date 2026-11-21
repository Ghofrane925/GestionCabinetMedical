# Medical Clinic Appointment Management

Django web application (back-office, front-office) and REST API (Django REST Framework)
to manage doctors, patients, specialties and appointments of a medical clinic.

## Technologies
- Python 3.12
- Django 5.2 (LTS)
- Django REST Framework
- uv (environment and dependency management)

## Prerequisites
Install `uv`: https://docs.astral.sh/uv/getting-started/installation/

## Installation (existing project)

```bash
# 1. Clone the repository, then enter its folder
git clone <repository-url>
cd 3A20WEB2

# 2. Create .venv and install the exact dependencies from uv.lock
uv sync

# 3. Create the SQLite database (db.sqlite3) and its tables
#    by applying the project's migration files
uv run python manage.py migrate

# 4. Create an administrator account to access /admin
uv run python manage.py createsuperuser

# 5. Start the development server
#    Application: http://127.0.0.1:8000/  |  Admin: http://127.0.0.1:8000/admin/
uv run python manage.py runserver
```

## Useful commands

| Command | Purpose |
|---|---|
| `uv run python manage.py makemigrations AccountApp AppointmentApp` | Generate migrations after model changes |
| `uv run python manage.py migrate` | Apply migrations to the database |
| `uv run python manage.py createsuperuser` | Create an administrator account |
| `uv run python manage.py runserver` | Start the development server |
| `uv run python manage.py test` | Run the tests |
| `uv add <package>` | Add a dependency |
| `uv remove <package>` | Remove a dependency |
| `uv sync` | Install dependencies from `uv.lock` |

## Project structure
- `AccountApp`: models User, Specialty, Doctor, Patient
- `AppointmentApp`: model Appointment (with the `Status` enumeration: pending, confirmed, cancelled)

## Configuration
- `AUTH_USER_MODEL = 'AccountApp.User'`
- `MEDIA_URL` / `MEDIA_ROOT` for prescriptions (PDF)

## Author
Bousnina Ghofrane
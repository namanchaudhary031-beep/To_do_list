# My To-Do List (Django)

A clean, lightweight task-management web application built with Django and SQLite. Create, edit, complete, and delete tasks through a server-rendered interface with status tracking and flash notifications.

## Features

- **Task Dashboard**: Displays total, pending, and completed task counts along with a table of all tasks.
- **Automatic Ordering**: Lists pending tasks before completed ones, ordered newest first (`ordering = ["completed", "-created_at"]`).
- **Full CRUD Support**: Create tasks with a title and optional description, edit existing tasks, and delete tasks with a confirmation page.
- **Quick Status Toggle**: Mark tasks as completed or pending via `POST` requests with CSRF protection.
- **Form Validation & Feedback**: Rejects blank/whitespace-only titles and displays status messages for actions.
- **Django Admin**: `Task` is registered in Django Admin with list display, completion status filters, and search across titles and descriptions.

## Tech Stack

- **Backend**: Python 3, Django (`Django>=4.2`)
- **Database**: SQLite (`db.sqlite3`)
- **Frontend**: Django Templates, HTML5, CSS (`tasks/static/tasks/css/style.css`)

## Running Locally

### Prerequisites

- Python 3.10+ (tested with Python 3.13 and Django 6.1)
- `pip`

### 1. Navigate to the project directory

```bash
cd to-do-list
```

### 2. Create and activate a virtual environment

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows (PowerShell):**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply database migrations

```bash
python manage.py migrate
```

### 5. (Optional) Create an admin user

If you want to access the Django Admin panel at `/admin/`:

```bash
python manage.py createsuperuser
```

### 6. Start the development server

```bash
python manage.py runserver
```

Open your browser and go to:

- **App**: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- **Admin**: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

> **Note:** On macOS/Linux, if `python` is not aliased to Python 3 outside an active virtual environment, use `python3` instead.

## Running Tests

Run the Django test suite (`tasks/tests.py`) with:

```bash
python manage.py test
```

## URL Routes

| URL | Method | Purpose |
| --- | --- | --- |
| `/` | `GET` | List all tasks and summary counts |
| `/add/` | `GET`, `POST` | Render form and create a new task |
| `/<int:pk>/edit/` | `GET`, `POST` | Render form and update an existing task |
| `/<int:pk>/toggle/` | `POST` | Toggle a task between pending and completed |
| `/<int:pk>/delete/` | `GET`, `POST` | Show delete confirmation and delete a task |
| `/admin/` | `GET`, `POST` | Django Admin interface |

## Project Structure

```text
to-do-list/
├── manage.py
├── requirements.txt
├── db.sqlite3
├── todo_project/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── tasks/
    ├── admin.py
    ├── apps.py
    ├── forms.py
    ├── models.py
    ├── tests.py
    ├── urls.py
    ├── views.py
    ├── migrations/
    │   └── 0001_initial.py
    ├── static/tasks/css/
    │   └── style.css
    └── templates/tasks/
        ├── base.html
        ├── task_list.html
        ├── task_form.html
        └── task_confirm_delete.html
```

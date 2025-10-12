[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/k4pNZww7)

# Setup

1. Clone the repository: `git clone https://github.com/uva-cs3240-f25/project-b-28.git`
2. Cd into the repository: `cd project-b-28`
3. Create and activate a virtual environment: `python -m venv venv` (might need to use `python3` instead of `python`) and `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Run the development server: `python manage.py runserver`, if everything is working, you should see a message saying "Starting development server at http://127.0.0.1:8000/"

# Project Structure:

```
{project_base_dir}/
├── manage.py
├── Procfile
├── README.md
├── requirements.txt
├── db.sqlite3
├── left-over-chef/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── auth/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   ├── views.py
│   ├── migrations/
│   ├── management/
│   │   └── commands/
│   ├── static/
│   │   └── auth/
│   │       └── css/
│   │           └── auth-shared.css
│   └── templates/
│       └── auth/
│           ├── login.html
│           ├── profile.html
│           └── register.html
├── staticfiles/
│   └── admin/
├── venv/
```

# Style guides

- Use snake_case for variable names.
- Use PascalCase for class names.
- Use kebab-case for file names.
- Use snake_case for function names.

# Contributing

- When pushing code, branch off from `dev` and create a `{name}-{description}` branch.
- When merging, create a PR to `dev`, this will trigger a CI/CD pipeline to test the code (still need to configure)
- After a sprint, we merge `dev` into `main` and deploy to production to heroku

# Sprint 2

## Auth

Use `django-allauth` for authentication.

## DB

Locally we will use `sqlite3` (built in and configured by default with django), but for production we will use `postgresql` on heroku.

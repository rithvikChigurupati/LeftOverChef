[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/k4pNZww7)

# Setup

1. Clone the repository: `git clone https://github.com/uva-cs3240-f25/project-b-28.git`
2. Cd into the repository: `cd project-b-28`
3. `git checkout dev` to switch to the dev branch
4. Create and activate a virtual environment: `python -m venv venv` (might need to use `python3` instead of `python`) and `source venv/bin/activate`
5. Install dependencies: `pip install -r requirements.txt`
6. Migrate the database: `python manage.py migrate`
7. (Optional) To set up .env file, create a `.env` file in the root directory and copy the env file content (send in group chat) into the file.
8. (Optional, needs step 7 to be done first), in order to make google auth works on your local machine, you would need to create a superuser by running `python manage.py createsuperuser`. Login with the superuser credentials to access the admin panel. And inside the admin panel inside social application -> google auth, enter the .env file entry to the according fields, and also make sure that the localhost:8000 is in the chosen site, section.
9. Run the development server: `python manage.py runserver`, if everything is working, you should see a message saying "Starting development server at http://127.0.0.1:8000/"
10. Before commit, make sure you make your own branch of `{your-name}-{description}` and push your changes to the branch.

# Project Structure:

```
{project_base_dir}/
├── manage.py
├── Procfile
├── README.md
├── requirements.txt
├── db.sqlite3
├── left-over-chef/          # Django project settings
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── templates/               # Shared templates
│   └── base.html           # Base template with common HTML structure
├── static/                  # Shared static files
│   └── css/
│       └── main.css        # Unified stylesheet for all pages
├── home/                    # Landing page app
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   ├── views.py
│   ├── migrations/
│   └── templates/
│       └── home/
│           └── landing.html
├── auth/                    # Authentication app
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
│   └── templates/
│       └── auth/
│           ├── login.html
│           ├── profile.html
│           └── register.html
├── staticfiles/             # Collected static files (Django collects here)
│   └── admin/
├── venv/                    # Virtual environment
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

# Architecture

## Apps

- **home**: Landing page and public-facing content
- **auth**: User authentication (login, register, profile)

## Templates

- **Base Template**: `templates/base.html` - shared HTML structure with Bootstrap, FontAwesome, and main.css
- **App Templates**: Each app has its own templates folder following Django conventions

## Styling

- **Unified CSS**: All styles consolidated in `static/css/main.css`
- **Bootstrap 5**: Used for responsive layout and components
- **FontAwesome 6**: Used for icons throughout the site
- **Color Scheme**: Primary green (#354f1f) for brand consistency

## Sprint 2

### Auth

Use `django-allauth` for authentication with Google OAuth support.

### DB

Locally we will use `sqlite3` (built in and configured by default with django), but for production we will use `postgresql` on heroku.

# User Management System (UMS)

[![Django](https://img.shields.io/badge/Django-6.0.3-green)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-14-blue)](https://www.postgresql.org/)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple)](https://getbootstrap.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)


[User Management System](https://github.com/user-attachments/assets/ea86b28d-2b83-43c9-ba15-be1855b157d7)


A comprehensive **User Management System** built with Django that provides separate interfaces for regular users and administrators. Regular users can sign up, log in, and access a personalized home page. Administrators have a dedicated dashboard to manage all users – they can view, search, add, edit, and delete user accounts. The system leverages Django’s built-in authentication framework and includes features like pagination, search, and session management.

---

## Table of Contents

- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Installation and Setup](#installation-and-setup)
  - [Prerequisites](#prerequisites)
  - [Step-by-Step Installation](#step-by-step-installation)
  - [Database Setup](#database-setup)
  - [Running the Server](#running-the-server)
- [Configuration Highlights](#configuration-highlights)
- [Application Modules](#application-modules)
  - [Views and URL Patterns](#views-and-url-patterns)
  - [Forms](#forms)
  - [Models](#models)
- [Templates Overview](#templates-overview)
- [Usage Guide](#usage-guide)
  - [Regular User](#regular-user)
  - [Administrator](#administrator)
- [Security Considerations](#security-considerations)
- [Testing](#testing)
- [Deployment Considerations](#deployment-considerations)
- [Troubleshooting](#troubleshooting)
- [Conclusion](#conclusion)
- [Acknowledgements](#acknowledgements)

---

## Features

- **User Authentication**
  - Signup with name, email, and password
  - Login for regular users
  - Logout
- **Admin Authentication**
  - Separate admin login page
  - Admin logout
- **Admin Dashboard**
  - List all non‑staff users (regular users)
  - Search users by name or email
  - Pagination (100 users per page)
  - Add a new user
  - Edit existing user details (name, email, password)
  - Delete a user
- **User Home Page**
  - Welcome message with user’s first name
  - Logout button
- **Security**
  - `@login_required` decorator for user home
  - `@user_passes_test` decorator to restrict admin views to superusers
  - `@never_cache` to prevent back button access after logout
- **Session Management**
  - Session expiry handled by Django defaults (can be configured)

---

## Technology Stack

- **Backend**: Python 3.x, Django 6.0.3
- **Database**: PostgreSQL (development) – easily switchable to SQLite
- **Frontend**: HTML, CSS (Bootstrap 5.3 via Bootswatch Lumen theme)
- **Additional Libraries**: `psycopg2-binary` (PostgreSQL adapter), `asgiref`, `sqlparse`

---

## Project Structure

```
UMS/                      # Project root
├── manage.py
├── requirements.txt
├── UMS/                   # Project configuration
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── accounts/              # Main application
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── forms.py
    ├── models.py
    ├── tests.py
    ├── urls.py
    ├── views.py
    ├── static/
    │   └── css/
    │       └── bootstrap.min.css
    └── templates/
        └── accounts/
            ├── base.html
            ├── user_base.html
            ├── admin_dashboard.html
            ├── admin_login.html
            ├── add_user.html
            ├── edit_user.html
            ├── home.html
            ├── login.html
            └── signup.html
```

---

## Installation and Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- PostgreSQL (or SQLite for simpler setup)
- Virtual environment tool (optional but recommended)

### Step-by-Step Installation

1. **Clone or Download the Project**
   ```bash
   git clone <repository-url>
   cd UMS
   ```

2. **Create and Activate a Virtual Environment**
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Database Setup

#### Using PostgreSQL (as configured)
- Ensure PostgreSQL is installed and running.
- Create a database named `ums` (or any name you prefer).
- Update the `DATABASES` setting in `UMS/settings.py` with your credentials:
  ```python
  DATABASES = {
      'default': {
          'ENGINE': 'django.db.backends.postgresql',
          'NAME': 'ums',
          'USER': 'postgres',
          'PASSWORD': 'your_password',
          'HOST': 'localhost',
          'PORT': '5432',
      }
  }
  ```

#### Using SQLite (alternative)
Comment out the PostgreSQL configuration and uncomment the SQLite section:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

4. **Apply Migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create a Superuser (Admin)**
   To access the admin dashboard, create a superuser:
   ```bash
   python manage.py createsuperuser
   ```
   Follow the prompts to set email/username and password. Note that the system uses email as the username field.

### Running the Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`.

---

## Configuration Highlights

- **Settings (`UMS/settings.py`)**
  - Installed apps include `accounts` and Django default apps.
  - Database configured for PostgreSQL (commented SQLite available).
  - `TIME_ZONE = 'Asia/Kolkata'` – adjust as needed.
  - Static files are served from the `static/` directory at project level.
  - Session age can be adjusted with `SESSION_COOKIE_AGE` (commented out, default is 2 weeks).

- **Static Files**
  - Bootstrap minified CSS is placed in `accounts/static/css/` and linked in base templates.

- **Templates**
  - Two base templates: `base.html` (for admin pages) and `user_base.html` (for user pages). Both include Bootstrap and a navigation bar.

---

## Application Modules

### accounts – Core Functionality

The `accounts` app handles all user and admin interactions.

#### Models

Although a custom `User` model is defined in `models.py`, **it is not used**. The project relies on Django’s built-in `User` model (`django.contrib.auth.models.User`). The custom model remains as legacy code and can be removed.

**Built-in User fields used:**
- `username` – stores email (as per view logic)
- `first_name` – stores user’s name
- `email`
- `password`
- `is_superuser` – indicates admin
- `is_staff` – unused (set to False for regular users)
- `is_active` – user account status

#### Forms (`forms.py`)

- **`UserForm`**: ModelForm for the custom `User` model (not actively used in views).
- **`SignupForm`**: Used for user registration with password confirmation and email uniqueness validation.
- **`LoginForm`**: Used in `admin_login` view; also referenced but not strictly required because `user_login` uses manual POST handling.

#### Views and URL Patterns

All views are decorated with `@never_cache` to prevent caching of authenticated pages.

| URL Pattern          | View Function        | Description                                                                                   | Access             |
|----------------------|----------------------|-----------------------------------------------------------------------------------------------|--------------------|
| `''`                 | `user_home`          | Displays welcome page for logged-in regular users. Redirects to login if not authenticated.   | Regular user       |
| `'login/'`           | `user_login`         | Handles user login. Uses `authenticate()` with email as username. Redirects to home on success.| Public             |
| `'logout/'`          | `user_logout`        | Logs out the current user and redirects to login page.                                        | Authenticated user |
| `'signup/'`          | `signup`             | Registers a new user. Checks for existing email.                                              | Public             |
| `'admin_login/'`     | `admin_login`        | Admin login page. Authenticates and redirects to admin dashboard if superuser.                | Public             |
| `'admin_logout/'`    | `admin_logout`       | Logs out admin and redirects to admin login.                                                  | Admin only         |
| `'admin_dashboard/'` | `admin_dashboard`    | Displays paginated list of non‑staff users with search functionality.                         | Admin (superuser)  |
| `'add_user/'`        | `add_user`           | Form to add a new user (creates Django user).                                                 | Admin (superuser)  |
| `'edit/<pk>'`        | `edit_user`          | Edit user details. Password update is optional.                                               | Admin (superuser)  |
| `'delete/<pk>'`      | `delete_user`        | Deletes the selected user.                                                                    | Admin (superuser)  |

**Decorators used:**
- `@login_required(login_url="login/")` – for `user_home`
- `@user_passes_test(superadmin_check, login_url="/admin_login/")` – for all admin views. The check function `superadmin_check` requires the user to be a superuser.

**Important Note on `superadmin_check`:** The function currently returns a redirect if the user is superuser, which is incorrect for a test function. It should return a boolean. However, because the decorator uses it, it might cause unexpected behavior. In practice, the intended check should be:
```python
def superadmin_check(user):
    return user.is_superuser
```
The current implementation may lead to errors; this should be corrected in production.

---

## Templates Overview

- **`base.html`** – Base template for admin pages. Includes a navbar with links to dashboard and add user.
- **`user_base.html`** – Base template for regular user pages. Navbar has only the brand.
- **`admin_dashboard.html`** – Displays user table with search, pagination, edit/delete buttons.
- **`admin_login.html`** – Admin login form.
- **`add_user.html`** – Form to add a new user (name, email, password).
- **`edit_user.html`** – Pre‑filled form to edit user (password field optional).
- **`home.html`** – Welcome page for logged-in users.
- **`login.html`** – User login form.
- **`signup.html`** – User registration form.

All templates extend the appropriate base and use Bootstrap classes for styling.

---

## Usage Guide

### Regular User

1. Navigate to `http://127.0.0.1:8000/signup/` and create an account.
2. After signup, you are redirected to the login page.
3. Log in with your email and password.
4. You will see the welcome page with your name and a logout button.
5. Click logout to end the session.

### Administrator

1. Visit `http://127.0.0.1:8000/admin_login/` and log in with superuser credentials.
2. You are redirected to the admin dashboard showing all regular users (non‑staff).
3. Use the search bar to filter users by name or email.
4. Click **Edit** to modify a user’s details. Leave password blank to keep current password.
5. Click **Delete** to remove a user (no confirmation prompt – consider adding one).
6. Click **Add User** from the navbar to create a new user.
7. Use the pagination links at the bottom to navigate through pages.
8. Click **Logout** (top right) to exit.

---

## Security Considerations

- **Authentication**: Django’s built-in authentication system handles password hashing and session management.
- **Access Control**: Admin views are protected by `@user_passes_test`, ensuring only superusers can access them.
- **Caching**: `@never_cache` is applied to all views to prevent sensitive pages from being cached.
- **CSRF Protection**: Enabled globally via middleware; all POST forms include `{% csrf_token %}`.
- **Password Storage**: Passwords are hashed using Django’s default `PBKDF2` algorithm (via `make_password` or `create_user`).
- **Session Security**: Session cookies are HTTP-only and secure if deployed with HTTPS.

---

## Testing

The project includes a `tests.py` file which is currently empty. It is recommended to write unit tests for:
- User registration (valid/invalid data)
- Login functionality
- Admin access restrictions
- CRUD operations on users
- Pagination and search

Example test structure can be added using Django’s `TestCase` class.

---

## Deployment Considerations

- **Environment Variables**: Move sensitive data (SECRET_KEY, database credentials) to environment variables.
- **Static Files**: Run `python manage.py collectstatic` and configure `STATIC_ROOT` for production.
- **Database**: Use a production-ready database (PostgreSQL, MySQL) with appropriate configuration.
- **Web Server**: Deploy with Gunicorn/uWSGI behind Nginx/Apache.
- **Security Settings**: Set `DEBUG = False`, configure `ALLOWED_HOSTS`, enable HTTPS, and set secure cookie options.
- **Caching**: Consider using a cache backend for sessions and pagination.

---

## Troubleshooting

| Issue                                      | Possible Solution                                                                 |
|--------------------------------------------|-----------------------------------------------------------------------------------|
| `django.db.utils.OperationalError`         | Check PostgreSQL service is running and credentials in settings are correct.      |
| Login always fails                          | Ensure email is used as username; check that user is active and password correct. |
| Admin dashboard shows no users              | Users with `is_staff=True` are filtered out; create regular users via signup.     |
| `@user_passes_test` redirect loop           | Fix `superadmin_check` to return boolean, not redirect.                           |
| Static files not loading                    | Run `python manage.py collectstatic` or ensure `STATICFILES_DIRS` points correctly.|
| Password change not working in edit user    | Password field must be filled to update; otherwise current password is retained.  |

---

## Conclusion

The User Management System provides a solid foundation for a Django application with separate user and admin interfaces. It demonstrates essential features like authentication, authorization, CRUD operations, pagination, and search. The codebase is well-structured and can be extended with additional functionality such as email verification, profile pages, or role-based permissions.

For further development, consider:
- Replacing the custom `User` model with a proper profile model extending Django’s User.
- Adding user confirmation dialogs for delete actions.
- Implementing password reset via email.
- Enhancing the UI with more Bootstrap components.

---

## Acknowledgements

- [Awesome Readme Templates](https://awesomeopensource.com/project/elangosundar/awesome-README-templates)
- [Awesome README](https://github.com/matiassingers/awesome-readme)
- [How to write a Good readme](https://bulldogjob.com/news/449-how-to-write-a-good-readme-for-your-github-project)
- [Django Documentation](https://docs.djangoproject.com/)
- [Bootstrap](https://getbootstrap.com/)

---

*Documentation generated on March 12, 2026.*

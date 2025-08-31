# DRF Provider Project

> I used Django in the past but my knowledge was a little bit rusty,  
> so I created this project as a refresher while learning Django REST Framework (DRF).

---

A learning project built with **Django** and **Django REST Framework (DRF)**.  
It demonstrates different ways to build APIs in DRF: function-based views, class-based views, mixins, generics, and viewsets.

---

## Features

- **Employees / Departments / Countries** data models.
- **Multiple view styles**:
  - Function Based Views (FBVs)
  - Class Based Views (CBVs)
  - Mixins
  - Generics
  - ViewSets with a router
- **Authentication**:
  - Session authentication (via `rest_framework.urls`)
  - Token authentication (via `get-api-auth-token/`)
- **Serialization** of nested relationships (Departments → Employees, Countries → Employees).

---

## Project Structure

- `drfprovider/urls.py` — project URL configuration.
- `drfproviderapp/models.py` — models for Employee, Department, Country.
- `drfproviderapp/serializers.py` — serializers for each model.
- `drfproviderapp/views.py` — multiple styles of views.
- `drfproviderapp/admin.py` — admin registration (if enabled).

---

## Models

### Employee

- `first_name`, `last_name`, `title`
- `has_passport`, `salary`, `hire_date`, `notes`
- `email`, `phone_number`
- Foreign keys:
  - `department` → Department
  - `country` → Country

### Department

- `name`, `location`

### Country

- `name`

---

## API Endpoints

### Function Based Views

- `GET /api/fbvemployees/`
- `GET /api/fbvemployees/<id>/`

### Class Based Views

- `GET /api/cbvemployees/`
- `GET /api/cbvemployees/<id>/`

### Mixins

- `GET /api/mbvemployees/`
- `GET /api/mbvemployees/<id>/`

### Generics

- `GET /api/gbvemployees/`
- `GET /api/gbvemployees/<id>/`

### ViewSets (via router)

- `GET /api/viewsetemployees/`
- `GET /api/viewsetdepartments/`
- `GET /api/viewsetcountries/`

### Authentication

- `POST /get-api-auth-token/` → obtain a token by sending username and password.

---

## Running Locally

1. Clone the repository:

```bash
   git clone <your-repo-url>
   cd drfprovider
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Apply migrations:

```bash
python manage.py migrate
```

4. Create a superuser (optional for admin access):

```bash
python manage.py createsuperuser
```

5. Start the development server:

```bash
python manage.py runserver
```

## Testing

This project includes automated tests for all endpoints
(Function Based Views, Class Based Views, Mixins, Generics, and ViewSets).

- Tests are located in:
- drfproviderapp/tests.py

To run all tests:

```bash
python manage.py test
```

Expected output:

```bash
Ran 16 tests in 0.591s

OK
Destroying test database for alias 'default'...
```

## Testing the API

- Browse the API with the DRF browsable interface at:

  - http://127.0.0.1:8000/api/fbvemployees/

- Authenticate using:
  - Session login at /api-auth/login/
  - Token auth via /get-api-auth-token/

## Notes

- The project is for learning and demonstration purposes.
  - It shows different DRF approaches side by side.
  - Adjust model field naming / relations for production use.

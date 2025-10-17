# business-invoicing-tool

Simple, modular Python API for managing invoices, customers and line items. Built with Django REST Framework for local development and testing.

## Table of Contents
- [Features](#features)
- [Requirements](#requirements)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [API Documentation](#api-documentation)
  - [Customers](#customers)
  - [Invoices](#invoices)
  - [Health Check](#health-check)
- [Development](#development)
  - [Running Tests](#running-tests)
  - [Code Quality](#code-quality)
  - [Database Migrations](#database-migrations)
- [Sample Data (Fixtures)](#sample-data-fixtures)
- [Configuration & Secrets](#configuration--secrets)
- [Production Deployment](#production-deployment)
- [Troubleshooting](#troubleshooting)

## Features
- RESTful API endpoints for invoices and customers
- OpenAPI / interactive docs via drf-spectacular (Swagger UI & ReDoc)
- SQLite database (configurable for Postgres)
- Modular app structure with `invoices` and `customers` apps
- Health check endpoint

## Requirements
- Python 3.10+ (3.12 recommended)
- pip
- Git

## Project Structure
- `invoice_tool/`      # Django project settings, URLs, and WSGI
- `invoices/`          # Invoices app (models, views, serializers, URLs)
- `customers/`         # Customers app (models, views, serializers, URLs)
- `manage.py`          # Django management script
- `db.sqlite3`         # SQLite database
- `.env`               # Environment variables (create this)
- `requirements.txt`   # Python dependencies

## Quick Start
1. Clone the repository:
    ```
    git clone <repo-url>
    cd business-invoicing-tool
    ```

2. Create and activate virtual environment:
    ```bash
    python -m venv .venv
    # macOS / Linux
    source .venv/bin/activate
    # Windows (Powershell)
    .venv\Scripts\Activate.ps1
    ```

3. Upgrade pip and install dependencies:
    ```bash
    python -m pip install --upgrade pip
    pip install -r requirements.txt
    ```

4. Create environment variables:
    Create a `.env` file in the project root with:
    ```
    SECRET_KEY=your-secret-key-here
    DEBUG=True
    ALLOWED_HOSTS=*
    ```

5. Run database migrations:
    ```bash
    python manage.py migrate
    ```

6. Create a superuser (optional, for Django admin):
    ```bash
    python manage.py createsuperuser
    ```

7. Run the development server:
    ```bash
    python manage.py runserver 0.0.0.0:8000
    ```

8. Access the application:
    - API Root: http://localhost:8000/
    - Swagger UI: http://localhost:8000/api/schema/swagger-ui/
    - ReDoc: http://localhost:8000/api/schema/redoc/
    - Admin: http://localhost:8000/admin/
    - Health Check: http://localhost:8000/health/

## API Documentation

### Customers

#### List all customers
```http
GET /customers/
```

**Response (200 OK):**
```json
[
  {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "name": "Fedora Corp",
    "email": "contact@fedora.com",
    "created_at": "2025-10-17T10:30:00Z"
  },
  {
    "id": "550e8400-e29b-41d4-a716-446655440001",
    "name": "Tech Solutions Inc",
    "email": "info@techsolutions.com",
    "created_at": "2025-10-17T10:35:00Z"
  }
]
```

#### Create a new customer
```http
POST /customers/
Content-Type: application/json

{
  "name": "New Client Ltd",
  "email": "contact@newclient.com"
}
```

**Response (201 Created):**
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440002",
  "name": "New Client Ltd",
  "email": "contact@newclient.com",
  "created_at": "2025-10-17T11:00:00Z"
}
```

#### Retrieve customer details
```http
GET /customers/{id}/
```

**Response (200 OK):**
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "name": "Fedora Corp",
  "email": "contact@fedora.com",
  "created_at": "2025-10-17T10:30:00Z"
}
```

**Note:** Customer updates (PUT/PATCH) and deletions (DELETE) are not supported. To modify customer information, you must create a new customer record.

### Invoices

#### List all invoices
```http
GET /invoices/
```

**Response (200 OK):**
```json
[
  {
    "id": "660e8400-e29b-41d4-a716-446655440000",
    "customer": "550e8400-e29b-41d4-a716-446655440000",
    "issue_date": "2025-10-01",
    "due_date": "2025-10-31",
    "status": "pending",
    "created_at": "2025-10-17T10:30:00Z",
    "invoice_items": [
      {
        "id": 1,
        "description": "Consulting Services",
        "quantity": 10,
        "unit_price": "150.00",
        "total": "1500.00"
      },
      {
        "id": 2,
        "description": "Development Work",
        "quantity": 5,
        "unit_price": "200.00",
        "total": "1000.00"
      }
    ],
    "total": "2500.00"
  }
]
```

#### Create a new invoice
```http
POST /invoices/
Content-Type: application/json

{
  "customer": "550e8400-e29b-41d4-a716-446655440000",
  "issue_date": "2025-10-15",
  "due_date": "2025-11-15",
  "status": "pending",
  "invoice_items": [
    {
      "description": "Web Development",
      "quantity": 40,
      "unit_price": "100.00"
    },
    {
      "description": "UI/UX Design",
      "quantity": 20,
      "unit_price": "80.00"
    }
  ]
}
```

**Response (201 Created):**
```json
{
  "id": "660e8400-e29b-41d4-a716-446655440001",
  "customer": "550e8400-e29b-41d4-a716-446655440000",
  "issue_date": "2025-10-15",
  "due_date": "2025-11-15",
  "status": "pending",
  "created_at": "2025-10-17T11:00:00Z",
  "invoice_items": [
    {
      "id": 3,
      "description": "Web Development",
      "quantity": 40,
      "unit_price": "100.00",
      "total": "4000.00"
    },
    {
      "id": 4,
      "description": "UI/UX Design",
      "quantity": 20,
      "unit_price": "80.00",
      "total": "1600.00"
    }
  ],
  "total": "5600.00"
}
```

#### Retrieve invoice details
```http
GET /invoices/{id}/
```

**Response (200 OK):**
```json
{
  "id": "660e8400-e29b-41d4-a716-446655440000",
  "customer": "550e8400-e29b-41d4-a716-446655440000",
  "issue_date": "2025-10-01",
  "due_date": "2025-10-31",
  "status": "pending",
  "created_at": "2025-10-17T10:30:00Z",
  "invoice_items": [
    {
      "id": 1,
      "description": "Consulting Services",
      "quantity": 10,
      "unit_price": "150.00",
      "total": "1500.00"
    }
  ],
  "total": "1500.00"
}
```

#### Update an invoice
```http
PATCH /invoices/{id}/
Content-Type: application/json

{
  "status": "paid",
  "invoice_items": [
    {
      "description": "Consulting Services",
      "quantity": 15,
      "unit_price": "150.00"
    }
  ]
}
```

**Response (200 OK):**
```json
{
  "id": "660e8400-e29b-41d4-a716-446655440000",
  "customer": "550e8400-e29b-41d4-a716-446655440000",
  "issue_date": "2025-10-01",
  "due_date": "2025-10-31",
  "status": "paid",
  "created_at": "2025-10-17T10:30:00Z",
  "invoice_items": [
    {
      "id": 5,
      "description": "Consulting Services",
      "quantity": 15,
      "unit_price": "150.00",
      "total": "2250.00"
    }
  ],
  "total": "2250.00"
}
```

### Health Check

#### System health check
```http
GET /health/
```

**Response (200 OK):**
```json
{
  "status": "ok",
  "timestamp": "2025-10-17T11:30:00Z"
}
```

## Development

### Running Tests

Tests are organized per app (customers, invoices) using Django's test framework. Each test file includes:
- **Model tests**: Validate model creation, relationships, and methods
- **API tests**: Validate endpoint behavior, request/response formats, and error handling

#### Run all tests
```bash
python manage.py test
```

#### Run tests for a specific app
```bash
python manage.py test customers
python manage.py test invoices
```

#### Run a specific test class
```bash
python manage.py test customers.tests.CustomerModelTest
python manage.py test invoices.tests.InvoicesAPITest
```

#### Run a specific test method
```bash
python manage.py test customers.tests.CustomerAPITest.test_create_customer
python manage.py test invoices.tests.InvoicesModelTest.test_invoice_creation
```

#### Run tests with verbose output
```bash
python manage.py test --verbosity=2
```

### Code Quality

To follow PEP style guidelines:
- Lint with flake8:
    ```bash
    flake8
    ```
- Format with black:
    ```bash
    black .
    ```

### Database Migrations

- Create a new migration after model changes:
    ```bash
    python manage.py makemigrations
    ```
- Apply migrations:
    ```bash
    python manage.py migrate
    ```

## Configuration & Secrets
- Store sensitive values in environment variables or a secrets manager
- Never commit `.env` or credentials to version control
- Use strong `SECRET_KEY` for production deployments

## Sample Data (Fixtures)

Fixtures contain sample/dummy data for customers and invoices that can be used to populate the database. Each app has its own fixture file.

**For detailed information about fixtures, sample data included, and advanced usage, see [FIXTURES_GUIDE.md](./FIXTURES_GUIDE.md).**

#### Load all fixtures
```bash
python3 manage.py loaddata customers/fixtures/customers.json invoices/fixtures/invoices.json
```

#### Load specific fixtures
```bash
# Load only customers fixture
python3 manage.py loaddata customers/fixtures/customers.json

# Load only invoices fixture
python3 manage.py loaddata invoices/fixtures/invoices.json
```

#### Fixture contents
- **customers.json**: 8 sample customer records with realistic company names and emails
- **invoices.json**: 5 sample invoices with 8 invoice items, spanning different statuses (pending, paid, overdue)

#### View loaded data
After loading fixtures, you can view the data via:
- API: http://localhost:8000/customers/ and http://localhost:8000/invoices/
- Django Admin: http://localhost:8000/admin/

#### Reset database (optional)
To clear all data and start fresh:
```bash
python3 manage.py flush
python3 manage.py migrate
```

## Production Deployment

- Use Postgres instead of SQLite for production
- Enable HTTPS and use secure secret management
- Set `DEBUG=False` in production
- Use Gunicorn or similar WSGI server with multiple workers

## Troubleshooting
- **Dependencies fail to install**: Check Python version (3.10+) and upgrade pip
- **Database connection errors**: Verify database file exists or Postgres is running
- **Port already in use**: Use a different port: `python manage.py runserver 0.0.0.0:8001`
- **Admin not accessible**: Run `python manage.py createsuperuser` to create an admin account

---

For repository-specific adjustments, update the `.env` file and settings as needed.
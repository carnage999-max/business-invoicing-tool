# Fixtures Quick Reference Guide

## Overview
Fixtures are pre-defined sample data (in JSON format) that can be loaded into the database to populate it with realistic test data.

## Directory Structure
```
business-invoicing-tool/
├── customers/
│   └── fixtures/
│       ├── README.md
│       └── customers.json (8 sample customers)
└── invoices/
    └── fixtures/
        ├── README.md
        └── invoices.json (5 invoices with 8 items)
```

## Quick Start

### 1. Load all fixtures at once
```bash
python3 manage.py loaddata customers/fixtures/customers.json invoices/fixtures/invoices.json
```

### 2. Load individual fixtures
```bash
# Customers only
python3 manage.py loaddata customers/fixtures/customers.json

# Invoices only (requires customers to be loaded first)
python3 manage.py loaddata invoices/fixtures/invoices.json
```

### 3. Verify data is loaded
```bash
# Check via API
curl http://localhost:8000/customers/
curl http://localhost:8000/invoices/

# Or access Django admin
http://localhost:8000/admin/
```

## Fixture Data Summary

### Customers Fixture (customers.json)
- **Total Records**: 8 companies
- **Fields**: id (UUID), name, email, created_at
- **Use Cases**: Testing customer listing, searching, and filtering

### Invoices Fixture (invoices.json)
- **Total Invoices**: 5
- **Total Items**: 8 line items across invoices
- **Statuses**: 1 paid, 3 pending, 1 overdue
- **Fields**: id (UUID), customer (FK), issue_date, due_date, status, created_at
- **Item Fields**: invoice (FK), description, quantity, unit_price, total
- **Use Cases**: Testing invoice retrieval, filtering by status, calculations

## Important Notes

1. **Dependencies**: Load customers before invoices (invoices reference customers)
2. **Primary Keys**: Both use UUID as primary key - values are predefined in JSON
3. **Validation**: All data is pre-validated and follows business rules
4. **Testing**: Test database uses fresh data, fixtures don't affect test runs
5. **Idempotency**: Loading same fixture twice duplicates data (use `flush` to reset)

## Common Commands

### Reset and reload fixtures
```bash
# Clear all data
python3 manage.py flush

# Re-apply migrations
python3 manage.py migrate

# Reload fixtures
python3 manage.py loaddata customers/fixtures/customers.json invoices/fixtures/invoices.json
```

### View fixture syntax/format
```bash
# Pretty print customer fixture
python3 -m json.tool customers/fixtures/customers.json

# Pretty print invoices fixture
python3 -m json.tool invoices/fixtures/invoices.json
```

### Create new fixtures (after modifying data in admin)
```bash
# Export customers data to fixture
python3 manage.py dumpdata customers.Customer > customers/fixtures/customers.json

# Export invoices data to fixture
python3 manage.py dumpdata invoices.Invoices invoices.InvoiceItems > invoices/fixtures/invoices.json
```

## Testing with Fixtures

Fixtures are useful for:
- ✅ Manual API testing via curl/Postman
- ✅ Development and prototyping
- ✅ Demo data for presentations
- ✅ Performance testing with realistic data

**Note**: Unit tests create their own test data via `setUp()` methods, so fixtures are not loaded during test runs.

## For More Information
See individual README files in each fixtures directory for detailed data samples and structure.

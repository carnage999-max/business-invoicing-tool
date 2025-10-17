# Customer Fixtures

This directory contains fixture files with sample customer data for the business invoicing tool.

## Files

- **customers.json** - Contains 8 sample customer records

## Sample Data

The fixture includes the following customers:

1. **Acme Corporation** - contact@acme.com
2. **Tech Solutions Inc** - info@techsolutions.com
3. **Global Enterprises Ltd** - hello@globalent.com
4. **Bright Innovations** - support@brightinnovations.com
5. **Digital Ventures** - business@digitalventures.com
6. **Creative Studio Co** - hello@creativestudio.com
7. **Financial Partners Group** - contact@fpgroup.com
8. **Premium Consulting** - inquiry@premiumconsulting.com

## Usage

### Load the fixture
```bash
python manage.py loaddata customers/fixtures/customers.json
```

### View loaded customers
After loading, you can view customers via:
- **API**: `GET /customers/`
- **Django Admin**: `/admin/customers/customer/`

### Reset customers data
```bash
python manage.py flush customers
python manage.py loaddata customers/fixtures/customers.json
```

## Notes

- Each customer has a unique UUID as primary key
- Email addresses are unique and cannot be duplicated
- Customer records cannot be updated or deleted via API (read-only after creation)
- Use `created_at` field for tracking when customers were added to the system

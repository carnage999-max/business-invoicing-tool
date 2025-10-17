# Invoice Fixtures

This directory contains fixture files with sample invoice data for the business invoicing tool.

## Files

- **invoices.json** - Contains 5 sample invoices with 8 related invoice items

## Sample Data

The fixture includes the following invoices:

### Invoice 1 (Paid)
- **Customer**: Acme Corporation
- **Issue Date**: 2025-10-01
- **Due Date**: 2025-10-31
- **Status**: Paid
- **Items**:
  - Web Development Services (40 × $100.00 = $4,000.00)
  - UI/UX Design (20 × $80.00 = $1,600.00)
- **Total**: $5,600.00

### Invoice 2 (Pending)
- **Customer**: Tech Solutions Inc
- **Issue Date**: 2025-10-05
- **Due Date**: 2025-11-05
- **Status**: Pending
- **Items**:
  - Cloud Infrastructure Setup (30 × $120.00 = $3,600.00)
  - System Administration (10 × $95.00 = $950.00)
- **Total**: $4,550.00

### Invoice 3 (Overdue)
- **Customer**: Global Enterprises Ltd
- **Issue Date**: 2025-09-20
- **Due Date**: 2025-10-20
- **Status**: Overdue
- **Items**:
  - Business Consulting (50 × $150.00 = $7,500.00)
- **Total**: $7,500.00

### Invoice 4 (Pending)
- **Customer**: Bright Innovations
- **Issue Date**: 2025-10-10
- **Due Date**: 2025-11-10
- **Status**: Pending
- **Items**:
  - Brand Strategy & Design (25 × $110.00 = $2,750.00)
- **Total**: $2,750.00

### Invoice 5 (Pending)
- **Customer**: Digital Ventures
- **Issue Date**: 2025-10-08
- **Due Date**: 2025-11-08
- **Status**: Pending
- **Items**:
  - Mobile App Development (60 × $130.00 = $7,800.00)
  - API Integration (15 × $100.00 = $1,500.00)
- **Total**: $9,300.00

## Usage

### Load the fixture
```bash
python manage.py loaddata invoices/fixtures/invoices.json
```

### Load customers first (dependency)
Invoices depend on customers, so ensure customers are loaded first:
```bash
python manage.py loaddata customers/fixtures/customers.json invoices/fixtures/invoices.json
```

### View loaded invoices
After loading, you can view invoices via:
- **API**: `GET /invoices/`
- **Django Admin**: `/admin/invoices/invoices/`

### Reset invoices data
```bash
python manage.py flush invoices
python manage.py loaddata invoices/fixtures/invoices.json
```

## Notes

- Each invoice has a unique UUID as primary key
- Invoice items are automatically calculated (quantity × unit_price = total)
- Invoices can have status: `pending`, `paid`, or `overdue`
- Due date must always be after the issue date
- Invoices cannot be deleted via API (only GET and PATCH allowed)
- The `total_amount` property sums all related invoice items

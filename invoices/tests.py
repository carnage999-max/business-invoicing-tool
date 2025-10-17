from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from datetime import date, timedelta
from decimal import Decimal
from .models import Invoices, InvoiceItems
from customers.models import Customer


class InvoicesModelTest(TestCase):
    """Test the Invoices model."""

    def setUp(self):
        """Create a test customer and invoice."""
        self.customer = Customer.objects.create(
            name="Test Company", email="test@company.com"
        )
        self.invoice = Invoices.objects.create(
            customer=self.customer,
            issue_date=date.today(),
            due_date=date.today() + timedelta(days=30),
            status="pending",
        )

    def test_invoice_creation(self):
        """Test that an invoice can be created."""
        self.assertEqual(self.invoice.customer.name, "Test Company")
        self.assertEqual(self.invoice.status, "pending")
        self.assertIsNotNone(self.invoice.id)
        self.assertIsNotNone(self.invoice.created_at)

    def test_invoice_string_representation(self):
        """Test invoice string representation."""
        expected = f"Invoice {self.invoice.id} for Test Company"
        self.assertEqual(str(self.invoice), expected)

    def test_invoice_total_amount_empty(self):
        """Test total amount calculation with no items."""
        self.assertEqual(self.invoice.total_amount, 0)

    def test_invoice_total_amount_with_items(self):
        """Test total amount calculation with items."""
        InvoiceItems.objects.create(
            invoice=self.invoice,
            description="Service A",
            quantity=10,
            unit_price=Decimal("100.00"),
        )
        InvoiceItems.objects.create(
            invoice=self.invoice,
            description="Service B",
            quantity=5,
            unit_price=Decimal("50.00"),
        )
        self.assertEqual(self.invoice.total_amount, Decimal("1250.00"))

    def test_invoice_status_choices(self):
        """Test invoice status choices."""
        valid_statuses = ["pending", "paid", "overdue"]
        for status_choice in valid_statuses:
            invoice = Invoices.objects.create(
                customer=self.customer,
                issue_date=date.today(),
                due_date=date.today() + timedelta(days=30),
                status=status_choice,
            )
            self.assertEqual(invoice.status, status_choice)


class InvoiceItemsModelTest(TestCase):
    """Test the InvoiceItems model."""

    def setUp(self):
        """Create a test invoice and items."""
        self.customer = Customer.objects.create(
            name="Test Company", email="test@company.com"
        )
        self.invoice = Invoices.objects.create(
            customer=self.customer,
            issue_date=date.today(),
            due_date=date.today() + timedelta(days=30),
            status="pending",
        )

    def test_invoice_item_creation(self):
        """Test that an invoice item can be created."""
        item = InvoiceItems.objects.create(
            invoice=self.invoice,
            description="Web Development",
            quantity=40,
            unit_price=Decimal("100.00"),
        )
        self.assertEqual(item.description, "Web Development")
        self.assertEqual(item.quantity, 40)
        self.assertEqual(item.unit_price, Decimal("100.00"))

    def test_invoice_item_total_calculation(self):
        """Test that total is calculated on save."""
        item = InvoiceItems.objects.create(
            invoice=self.invoice,
            description="Web Development",
            quantity=40,
            unit_price=Decimal("100.00"),
        )
        item.refresh_from_db()
        self.assertEqual(item.total, Decimal("4000.00"))

    def test_invoice_item_string_representation(self):
        """Test invoice item string representation."""
        item = InvoiceItems.objects.create(
            invoice=self.invoice,
            description="Service",
            quantity=5,
            unit_price=Decimal("50.00"),
        )
        expected = f"Item Service for Invoice {self.invoice.id} - Total: 250.00"
        self.assertEqual(str(item), expected)


class InvoicesAPITest(TestCase):
    """Test the Invoices API endpoints."""

    def setUp(self):
        """Set up test client and create test data."""
        self.client = APIClient()
        self.customer = Customer.objects.create(
            name="Acme Corp", email="contact@acme.com"
        )
        self.invoice = Invoices.objects.create(
            customer=self.customer,
            issue_date=date.today(),
            due_date=date.today() + timedelta(days=30),
            status="pending",
        )
        InvoiceItems.objects.create(
            invoice=self.invoice,
            description="Consulting Services",
            quantity=10,
            unit_price=Decimal("150.00"),
        )

    def test_list_invoices(self):
        """Test listing all invoices."""
        response = self.client.get("/invoices/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_create_invoice(self):
        """Test creating a new invoice."""
        data = {
            "customer": str(self.customer.id),
            "issue_date": str(date.today()),
            "due_date": str(date.today() + timedelta(days=30)),
            "status": "pending",
            "invoice_items": [
                {
                    "description": "Web Development",
                    "quantity": 40,
                    "unit_price": "100.00",
                }
            ],
        }
        response = self.client.post("/invoices/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["status"], "pending")
        self.assertEqual(len(response.data["invoice_items"]), 1)
        self.assertEqual(response.data["total"], "4000.00")

    def test_create_invoice_multiple_items(self):
        """Test creating invoice with multiple line items."""
        data = {
            "customer": str(self.customer.id),
            "issue_date": str(date.today()),
            "due_date": str(date.today() + timedelta(days=30)),
            "status": "pending",
            "invoice_items": [
                {
                    "description": "Web Development",
                    "quantity": 40,
                    "unit_price": "100.00",
                },
                {"description": "UI/UX Design", "quantity": 20, "unit_price": "80.00"},
            ],
        }
        response = self.client.post("/invoices/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(len(response.data["invoice_items"]), 2)
        self.assertEqual(response.data["total"], "5600.00")

    def test_create_invoice_invalid_due_date(self):
        """Test that due date before issue date is rejected."""
        data = {
            "customer": str(self.customer.id),
            "issue_date": str(date.today()),
            "due_date": str(date.today() - timedelta(days=5)),
            "status": "pending",
            "invoice_items": [
                {"description": "Service", "quantity": 1, "unit_price": "100.00"}
            ],
        }
        response = self.client.post("/invoices/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_invoice_invalid_status(self):
        """Test that invalid status is rejected."""
        data = {
            "customer": str(self.customer.id),
            "issue_date": str(date.today()),
            "due_date": str(date.today() + timedelta(days=30)),
            "status": "invalid_status",
            "invoice_items": [
                {"description": "Service", "quantity": 1, "unit_price": "100.00"}
            ],
        }
        response = self.client.post("/invoices/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_invoice_missing_customer(self):
        """Test that creating invoice without customer fails."""
        data = {
            "issue_date": str(date.today()),
            "due_date": str(date.today() + timedelta(days=30)),
            "status": "pending",
            "invoice_items": [
                {"description": "Service", "quantity": 1, "unit_price": "100.00"}
            ],
        }
        response = self.client.post("/invoices/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_retrieve_invoice(self):
        """Test retrieving a single invoice."""
        response = self.client.get(f"/invoices/{self.invoice.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(str(response.data["id"]), str(self.invoice.id))
        self.assertEqual(response.data["status"], "pending")
        self.assertEqual(len(response.data["invoice_items"]), 1)

    def test_retrieve_invoice_not_found(self):
        """Test retrieving a non-existent invoice."""
        fake_id = "660e8400-e29b-41d4-a716-446655440999"
        response = self.client.get(f"/invoices/{fake_id}/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_update_invoice_status(self):
        """Test updating invoice status."""
        data = {"status": "paid"}
        response = self.client.patch(
            f"/invoices/{self.invoice.id}/", data, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["status"], "paid")
        self.invoice.refresh_from_db()
        self.assertEqual(self.invoice.status, "paid")

    def test_update_invoice_items(self):
        """Test updating invoice items."""
        data = {
            "invoice_items": [
                {
                    "description": "Updated Service",
                    "quantity": 20,
                    "unit_price": "100.00",
                }
            ]
        }
        response = self.client.patch(
            f"/invoices/{self.invoice.id}/", data, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data["invoice_items"]), 1)
        self.assertEqual(
            response.data["invoice_items"][0]["description"], "Updated Service"
        )
        self.assertEqual(response.data["total"], "2000.00")

    def test_update_invoice_not_found(self):
        """Test updating a non-existent invoice."""
        fake_id = "660e8400-e29b-41d4-a716-446655440999"
        data = {"status": "paid"}
        response = self.client.patch(f"/invoices/{fake_id}/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_delete_invoice_not_allowed(self):
        """Test that DELETE is not allowed on invoices."""
        response = self.client.delete(f"/invoices/{self.invoice.id}/")
        self.assertEqual(response.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)

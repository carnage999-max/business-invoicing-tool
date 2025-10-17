from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from .models import Customer


class CustomerModelTest(TestCase):
    """Test the Customer model."""

    def setUp(self):
        """Create a test customer."""
        self.customer = Customer.objects.create(
            name="Test Company", email="test@company.com"
        )

    def test_customer_creation(self):
        """Test that a customer can be created."""
        self.assertEqual(self.customer.name, "Test Company")
        self.assertEqual(self.customer.email, "test@company.com")
        self.assertIsNotNone(self.customer.id)
        self.assertIsNotNone(self.customer.created_at)

    def test_customer_string_representation(self):
        """Test customer string representation."""
        self.assertEqual(str(self.customer), "Test Company")

    def test_customer_email_uniqueness(self):
        """Test that customer emails must be unique."""
        with self.assertRaises(Exception):
            Customer.objects.create(name="Another Company", email="test@company.com")


class CustomerAPITest(TestCase):
    """Test the Customer API endpoints."""

    def setUp(self):
        """Set up test client and create test customers."""
        self.client = APIClient()
        self.customer1 = Customer.objects.create(
            name="Acme Corp", email="contact@acme.com"
        )
        self.customer2 = Customer.objects.create(
            name="Tech Solutions", email="info@techsolutions.com"
        )

    def test_list_customers(self):
        """Test listing all customers."""
        response = self.client.get("/customers/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

    def test_create_customer(self):
        """Test creating a new customer."""
        data = {"name": "New Client Ltd", "email": "contact@newclient.com"}
        response = self.client.post("/customers/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["name"], "New Client Ltd")
        self.assertEqual(response.data["email"], "contact@newclient.com")
        self.assertTrue(Customer.objects.filter(email="contact@newclient.com").exists())

    def test_create_customer_invalid_email(self):
        """Test that creating a customer with duplicate email fails."""
        data = {"name": "Duplicate Email", "email": "contact@acme.com"}
        response = self.client.post("/customers/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_customer_missing_name(self):
        """Test that creating a customer without name fails."""
        data = {"email": "test@example.com"}
        response = self.client.post("/customers/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_retrieve_customer(self):
        """Test retrieving a single customer."""
        response = self.client.get(f"/customers/{self.customer1.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "Acme Corp")
        self.assertEqual(response.data["email"], "contact@acme.com")

    def test_retrieve_customer_not_found(self):
        """Test retrieving a non-existent customer."""
        fake_id = "550e8400-e29b-41d4-a716-446655440999"
        response = self.client.get(f"/customers/{fake_id}/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_update_customer_not_allowed(self):
        """Test that PATCH is not allowed on customers."""
        data = {"email": "newemail@acme.com"}
        response = self.client.patch(
            f"/customers/{self.customer1.id}/", data, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)

    def test_delete_customer_not_allowed(self):
        """Test that DELETE is not allowed on customers."""
        response = self.client.delete(f"/customers/{self.customer1.id}/")
        self.assertEqual(response.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)

    def test_put_customer_not_allowed(self):
        """Test that PUT is not allowed on customers."""
        data = {"name": "Updated Name", "email": "updated@acme.com"}
        response = self.client.put(
            f"/customers/{self.customer1.id}/", data, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)

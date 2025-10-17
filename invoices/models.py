from django.db import models
from uuid import uuid4


class Invoices(models.Model):
    status_choices = [
        ("pending", "Pending"),
        ("paid", "Paid"),
        ("overdue", "Overdue"),
    ]
    id = models.UUIDField(primary_key=True, default=uuid4, editable=False)
    customer = models.ForeignKey(
        "customers.Customer", on_delete=models.CASCADE, related_name="invoices"
    )
    issue_date = models.DateField()
    due_date = models.DateField()
    status = models.CharField(max_length=50, choices=status_choices)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Invoice {self.id} for {self.customer.name}"

    @property
    def total_amount(self):
        return sum(item.total for item in self.items.all())


class InvoiceItems(models.Model):
    invoice = models.ForeignKey(
        Invoices, on_delete=models.CASCADE, related_name="items"
    )
    description = models.CharField(max_length=255)
    quantity = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    total = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)

    def __str__(self):
        return f"Item {self.description} for Invoice {self.invoice.id} - Total: {self.total}"

    def save(self, *args, **kwargs):
        self.total = self.unit_price * self.quantity
        super().save(*args, **kwargs)

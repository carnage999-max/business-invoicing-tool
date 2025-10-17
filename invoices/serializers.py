import datetime
from rest_framework.serializers import ModelSerializer, ValidationError, DecimalField
from .models import Invoices, InvoiceItems


class InvoiceItemsSerializer(ModelSerializer):
    class Meta:
        model = InvoiceItems
        fields = ["id", "description", "quantity", "unit_price", "total"]


class InvoicesSerializer(ModelSerializer):
    invoice_items = InvoiceItemsSerializer(many=True, source="items")
    total = DecimalField(
        max_digits=10, decimal_places=2, read_only=True, source="total_amount"
    )

    class Meta:
        model = Invoices
        fields = [
            "id",
            "customer",
            "issue_date",
            "due_date",
            "status",
            "created_at",
            "invoice_items",
            "total",
        ]

    def validate_due_date(self, value):
        """Ensure due date is after issue date."""
        issue_date = self.initial_data.get("issue_date")
        if (
            issue_date
            and value < datetime.datetime.strptime(issue_date, "%Y-%m-%d").date()
        ):
            raise ValidationError("Due date must be after issue date.")
        return value

    def validate_status(self, value):
        """Ensure status is one of the allowed choices."""
        allowed_statuses = [choice[0] for choice in Invoices.status_choices]
        if value not in allowed_statuses:
            raise ValidationError(f"Status must be one of {allowed_statuses}.")
        return value

    def create(self, validated_data):
        items_data = validated_data.pop("items")
        invoice = Invoices.objects.create(**validated_data)
        for item_data in items_data:
            InvoiceItems.objects.create(invoice=invoice, **item_data)
        return invoice

    def update(self, instance, validated_data):
        items_data = validated_data.pop("items", None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()

        if items_data is not None:
            instance.items.all().delete()
            for item_data in items_data:
                InvoiceItems.objects.create(invoice=instance, **item_data)
        return instance

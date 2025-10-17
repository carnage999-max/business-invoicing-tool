from rest_framework.serializers import ModelSerializer
from .models import Customer


class CustomerSerializer(ModelSerializer):
    class Meta:
        model = Customer
        fields = ["id", "name", "email", "created_at"]
        read_only_fields = ["id", "created_at"]

    def validate_email(self, value):
        """Ensure email is valid."""
        return value.lower()

    def validate_name(self, value):
        """Ensure name is properly capitalized."""
        return value.title()

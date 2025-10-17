from rest_framework.viewsets import ModelViewSet
from .models import Invoices
from .serializers import InvoicesSerializer


class InvoicesViewSet(ModelViewSet):
    queryset = Invoices.objects.all()
    serializer_class = InvoicesSerializer
    http_method_names = ["get", "post", "patch"]
    lookup_field = "id"

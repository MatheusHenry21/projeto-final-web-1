from rest_framework.viewsets import ModelViewSet
from .models import Cliente
from .serializers import ClienteSerializer


class ClienteViewSet(ModelViewSet):
    queryset = Cliente.objects.filter(deletado=False)
    serializer_class = ClienteSerializer

    def perform_destroy(self, instance):
        instance.deletado = True
        instance.save()
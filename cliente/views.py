from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from rest_framework.viewsets import ModelViewSet

from .models import Cliente
from .serializers import ClienteSerializer


@method_decorator(cache_page(60), name='list')
class ClienteViewSet(ModelViewSet):
    queryset = Cliente.objects.filter(deletado=False).order_by('id')
    serializer_class = ClienteSerializer
    search_fields = ['nome', 'cpf', 'email']

    def perform_destroy(self, instance):
        instance.deletado = True
        instance.save()
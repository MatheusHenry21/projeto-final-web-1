from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from rest_framework.viewsets import ModelViewSet

from .models import Veiculo
from .serializers import VeiculoSerializer


@method_decorator(cache_page(60), name='list')
class VeiculoViewSet(ModelViewSet):
    queryset = Veiculo.objects.filter(deletado=False).order_by('id')
    serializer_class = VeiculoSerializer
    search_fields = ['placa', 'marca', 'modelo']

    def perform_destroy(self, instance):
        instance.deletado = True
        instance.save()
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from rest_framework.viewsets import ModelViewSet

from .models import Servico
from .serializers import ServicoSerializer


@method_decorator(cache_page(60), name='list')
class ServicoViewSet(ModelViewSet):
    queryset = Servico.objects.filter(deletado=False)
    serializer_class = ServicoSerializer

    def perform_destroy(self, instance):
        instance.deletado = True
        instance.save()
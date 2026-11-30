from rest_framework.viewsets import ModelViewSet
from .models import Servico
from .serializers import ServicoSerializer


class ServicoViewSet(ModelViewSet):
    queryset = Servico.objects.filter(deletado=False)
    serializer_class = ServicoSerializer

    def perform_destroy(self, instance):
        instance.deletado = True
        instance.save()
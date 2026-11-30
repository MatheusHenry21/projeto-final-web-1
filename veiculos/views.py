from rest_framework.viewsets import ModelViewSet
from .models import Veiculo
from .serializers import VeiculoSerializer


class VeiculoViewSet(ModelViewSet):
    queryset = Veiculo.objects.filter(deletado=False)
    serializer_class = VeiculoSerializer

    def perform_destroy(self, instance):
        instance.deletado = True
        instance.save()
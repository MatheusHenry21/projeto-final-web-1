from django.urls import include, path
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.routers import DefaultRouter

from servicos.views import ServicoViewSet
from veiculos.views import VeiculoViewSet

router = DefaultRouter()
router.register('veiculos', VeiculoViewSet)
router.register('servicos', ServicoViewSet)


@api_view(['GET'])
def versao_api(request):
    return Response({'versao': request.version})


urlpatterns = [
    path('', versao_api, name='versao-api'),
    path('', include(router.urls)),
]
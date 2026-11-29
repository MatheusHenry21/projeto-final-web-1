from django.urls import path
from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(['GET'])
def versao_api(request):
    return Response({'versao': request.version})


urlpatterns = [
    path('', versao_api, name='versao-api'),
]
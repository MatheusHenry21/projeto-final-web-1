from rest_framework.routers import DefaultRouter
from .views import ServicoViewSet

router = DefaultRouter()
router.register('servicos', ServicoViewSet)

urlpatterns = router.urls
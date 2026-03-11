from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, StockViewSet, SaleViewSet

router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='product')
router.register(r'stocks', StockViewSet, basename='stock')
router.register(r'sales', SaleViewSet, basename='sale')

urlpatterns = router.urls

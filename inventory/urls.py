from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PartViewSet, PartTransactionViewSet, MaterialFlowViewSet, InventorySpendViewSet

router = DefaultRouter()
router.register(r'parts', PartViewSet, basename='part')
router.register(r'transactions', PartTransactionViewSet, basename='transaction')
router.register(r'material-flows', MaterialFlowViewSet, basename='material-flow')
router.register(r'inventory-spends', InventorySpendViewSet, basename='inventory-spend')

urlpatterns = [
    path('', include(router.urls)),
]
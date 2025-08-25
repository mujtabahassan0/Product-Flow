from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import OrderPromDateViewSet, SalesViewSet

router = DefaultRouter()
router.register(r'orders', OrderPromDateViewSet, basename='order')
router.register(r'sales', SalesViewSet, basename='sale')

urlpatterns = [
    path('', include(router.urls)),
]
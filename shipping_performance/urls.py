from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import GroupViewSet, AssemblyViewSet, ShippingPerformanceViewSet

router = DefaultRouter()
router.register(r'groups', GroupViewSet, basename='group')
router.register(r'assemblies', AssemblyViewSet, basename='assembly')
router.register(r'shipping-performance', ShippingPerformanceViewSet, basename='shipping-performance')

urlpatterns = [
    path('', include(router.urls)),
]
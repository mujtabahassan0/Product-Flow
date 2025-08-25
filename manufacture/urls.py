from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import FacilityViewSet, PlantViewSet, ProcessFlowViewSet, MadeViewSet

router = DefaultRouter()
router.register(r'facilities', FacilityViewSet, basename='facility')
router.register(r'plants', PlantViewSet, basename='plant')
router.register(r'process-flows', ProcessFlowViewSet, basename='process-flow')
router.register(r'made-items', MadeViewSet, basename='made-item')

urlpatterns = [
    path('', include(router.urls)),
]
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import Dashboard

router = DefaultRouter()
router.register(r'dashboard', Dashboard, basename='dashboard')

urlpatterns = [
    path('', include(router.urls)),
]
from rest_framework_simplejwt.views import TokenRefreshView
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *

# Create a router and register our viewset with it.
router = DefaultRouter()
router.register(r'user', CustomUserViewSet, basename='user')

urlpatterns = [
    # Include the router's URLs
    path('', include(router.urls)),
    path('user/token-refresh/', CustomAccessTokenFromRefreshView.as_view(), name='refresh'),
]



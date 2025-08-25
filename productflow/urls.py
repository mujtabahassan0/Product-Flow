from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls),
    
    path('api/v0/', include('business_vendors.urls')),
    path('api/v0/', include('manufacture.urls')),
    path('api/v0/', include('inventory.urls')),
    path('api/v0/', include('shipping_performance.urls')),
    path('api/v0/', include('transactions.urls')),
    path('api/v0/', include('account.urls')),
    path('api/v0/', include('dashboard.urls')),
    
]
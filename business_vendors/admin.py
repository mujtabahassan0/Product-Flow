# business_vendors/admin.py
from django.contrib import admin
from django_neomodel import admin as neo_admin
from .models import Customer, Dealers, Supplier

# Create admin classes
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('customer_name', 'customer_country', 'customer_city')
    search_fields = ('customer_name', 'customer_country')

class DealersAdmin(admin.ModelAdmin):
    list_display = ('dealer_name', 'dealer_country', 'dealer_city')
    search_fields = ('dealer_name', 'dealer_country')

class SupplierAdmin(admin.ModelAdmin):
    list_display = ('supplier_name', 'supplier_country', 'total_onhand')
    search_fields = ('supplier_name', 'supplier_country')

# Register models with the Neo4j admin
neo_admin.register(Customer, CustomerAdmin)
neo_admin.register(Dealers, DealersAdmin)
neo_admin.register(Supplier, SupplierAdmin)
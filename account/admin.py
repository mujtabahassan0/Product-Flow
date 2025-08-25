from django.contrib import admin
from .models import CustomUser

# Custom admin class for CustomUser model
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'company_email', 'country', 'state', 'description', 'company_website', 'is_active', 'is_staff', 'is_superuser')
    search_fields = ('company_email', 'company_name')

# Registering CustomUser model in Django Admin
admin.register(CustomUser, CustomUserAdmin)

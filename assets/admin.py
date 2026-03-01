from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Department, User, Asset, MaintenanceLog

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Department Info', {'fields': ('department',)}),
    )
    list_display = ('username', 'email', 'first_name', 'last_name', 'department', 'is_staff')

@admin.register(Asset)
class AssetAdmin(admin.ModelAdmin):
    list_display = ('name', 'cost', 'assigned_to')

# FIXED: MaintenanceLogAdmin updated to use 'service_date' instead of 'date_repaired'
@admin.register(MaintenanceLog)
class MaintenanceLogAdmin(admin.ModelAdmin):
    # list_display[1] now correctly refers to 'service_date'
    list_display = ('asset', 'service_date', 'cost', 'description')
    # list_filter[0] now correctly refers to 'service_date'
    list_filter = ('service_date', 'asset')
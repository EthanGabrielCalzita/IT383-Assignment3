from django.urls import path
from .views import DashboardView, AssetListView, MaintenanceCreateView, export_assets_csv

urlpatterns = [
    path('', DashboardView.as_view(), name='dashboard'),
    path('assets/', AssetListView.as_view(), name='asset_list'),
    path('asset/<int:pk>/maintain/', MaintenanceCreateView.as_view(), name='maintenance_create'),
    # NEW: CSV Export Route
    path('export/csv/', export_assets_csv, name='export_assets_csv'),
]
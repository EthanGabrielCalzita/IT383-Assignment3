import csv
from django.http import HttpResponse
from django.views.generic import TemplateView, ListView, CreateView
from django.db.models import Sum, DecimalField
from django.db.models.functions import Coalesce
from django.urls import reverse_lazy
from django.shortcuts import get_object_or_404
from .models import Department, Asset, MaintenanceLog

class DashboardView(TemplateView):
    template_name = 'assets/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        departments_cost_queryset = Department.objects.annotate(
            total_cost=Coalesce(
                Sum('users__assets__cost'), 
                0, 
                output_field=DecimalField()
            )
        ).values('name', 'total_cost').order_by('-total_cost')
        context['cost_by_department'] = list(departments_cost_queryset)
        return context

# PART 1: Implementing Pagination (5 assets per page)
class AssetListView(ListView):
    model = Asset
    template_name = 'assets/asset_list.html'
    context_object_name = 'assets'
    paginate_by = 5  # Pagination requirement

    def get_queryset(self):
        return Asset.objects.annotate(
            repair_total=Coalesce(
                Sum('maintenance_logs__cost'), 
                0.00, 
                output_field=DecimalField()
            )
        ).order_by('name')

# PART 2: Maintenance Logic
class MaintenanceCreateView(CreateView):
    model = MaintenanceLog
    template_name = 'assets/maintenance_form.html'
    fields = ['service_date', 'description', 'cost'] # Updated field names
    success_url = reverse_lazy('asset_list')

    def form_valid(self, form):
        asset = get_object_or_404(Asset, pk=self.kwargs['pk'])
        form.instance.asset = asset
        return super().form_valid(form)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['asset'] = get_object_or_404(Asset, pk=self.kwargs['pk'])
        return context

# PART 3: Data Export (CSV Generation)
def export_assets_csv(request):
    # Create the HttpResponse object with the appropriate CSV header.
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="asset_report.csv"'

    writer = csv.writer(response)
    # Header row
    writer.writerow(['Asset Name', 'Cost', 'Assigned User', 'Department'])

    # Data rows
    assets = Asset.objects.all().select_related('assigned_to', 'assigned_to__department')
    for asset in assets:
        user = asset.assigned_to.username if asset.assigned_to else "Unassigned"
        dept = asset.assigned_to.department.name if asset.assigned_to and asset.assigned_to.department else "N/A"
        writer.writerow([asset.name, asset.cost, user, dept])

    return response
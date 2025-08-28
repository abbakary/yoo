from django.contrib import admin
from django.urls import path, re_path
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TemplateView.as_view(template_name='index.html'), name='dashboard'),
    path('customers/register/', TemplateView.as_view(template_name='customer-registration.html'), name='customer_register'),
    path('customers/list/', TemplateView.as_view(template_name='customer-list.html'), name='customer_list'),
    path('customers/search/', TemplateView.as_view(template_name='customer-search.html'), name='customer_search'),
    path('orders/create/', TemplateView.as_view(template_name='order-create.html'), name='order_create'),
    path('orders/list/', TemplateView.as_view(template_name='order-list.html'), name='order_list'),
    path('orders/tracking/', TemplateView.as_view(template_name='order-tracking.html'), name='order_tracking'),
    path('analytics/overview/', TemplateView.as_view(template_name='analytics-overview.html'), name='analytics_overview'),
    path('analytics/performance/', TemplateView.as_view(template_name='analytics-performance.html'), name='analytics_performance'),
    path('analytics/customer/', TemplateView.as_view(template_name='analytics-customer.html'), name='analytics_customer'),
    path('analytics/service/', TemplateView.as_view(template_name='analytics-service.html'), name='analytics_service'),
    path('analytics/revenue/', TemplateView.as_view(template_name='analytics-revenue.html'), name='analytics_revenue'),
    path('reports/daily/', TemplateView.as_view(template_name='reports-daily.html'), name='reports_daily'),
    path('reports/customer/', TemplateView.as_view(template_name='reports-customer.html'), name='reports_customer'),
    path('reports/service/', TemplateView.as_view(template_name='reports-service.html'), name='reports_service'),
    path('reports/financial/', TemplateView.as_view(template_name='reports-financial.html'), name='reports_financial'),
    path('reports/custom/', TemplateView.as_view(template_name='reports-custom.html'), name='reports_custom'),
    path('settings/general/', TemplateView.as_view(template_name='settings-general.html'), name='settings_general'),
    path('settings/services/', TemplateView.as_view(template_name='settings-services.html'), name='settings_services'),
    path('settings/users/', TemplateView.as_view(template_name='settings-users.html'), name='settings_users'),
    path('settings/backup/', TemplateView.as_view(template_name='settings-backup.html'), name='settings_backup'),
    re_path(r'^.*$', TemplateView.as_view(template_name='index.html')),  # fallback
]

from django.views.generic import TemplateView

class DashboardView(TemplateView):
    template_name = 'index.html'

class CustomerRegistrationView(TemplateView):
    template_name = 'customer-registration.html'

class CustomerListView(TemplateView):
    template_name = 'customer-list.html'

class CustomerSearchView(TemplateView):
    template_name = 'customer-search.html'

class CustomerManagerView(TemplateView):
    template_name = 'customer-manager.html'

class OrderCreateView(TemplateView):
    template_name = 'order-create.html'

class OrderListView(TemplateView):
    template_name = 'order-list.html'

class OrderTrackingView(TemplateView):
    template_name = 'order-tracking.html'

class AnalyticsOverviewView(TemplateView):
    template_name = 'analytics-overview.html'

class AnalyticsPerformanceView(TemplateView):
    template_name = 'analytics-performance.html'

class AnalyticsCustomerView(TemplateView):
    template_name = 'analytics-customer.html'

class AnalyticsServiceView(TemplateView):
    template_name = 'analytics-service.html'

class AnalyticsRevenueView(TemplateView):
    template_name = 'analytics-revenue.html'

class ReportsDailyView(TemplateView):
    template_name = 'reports-daily.html'

class ReportsCustomerView(TemplateView):
    template_name = 'reports-customer.html'

class ReportsServiceView(TemplateView):
    template_name = 'reports-service.html'

class ReportsFinancialView(TemplateView):
    template_name = 'reports-financial.html'

class ReportsCustomView(TemplateView):
    template_name = 'reports-custom.html'

class SettingsGeneralView(TemplateView):
    template_name = 'settings-general.html'

class SettingsServicesView(TemplateView):
    template_name = 'settings-services.html'

class SettingsUsersView(TemplateView):
    template_name = 'settings-users.html'

class SettingsBackupView(TemplateView):
    template_name = 'settings-backup.html'

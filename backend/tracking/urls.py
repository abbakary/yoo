from django.urls import path, re_path
from . import views

urlpatterns = [
    path('', views.DashboardView.as_view(), name='dashboard'),
    path('customers/register/', views.CustomerRegistrationView.as_view(), name='customer_register'),
    path('customers/list/', views.CustomerListView.as_view(), name='customer_list'),
    path('customers/search/', views.CustomerSearchView.as_view(), name='customer_search'),
    path('customers/manage/', views.CustomerManagerView.as_view(), name='customer_manage'),
    path('orders/create/', views.OrderCreateView.as_view(), name='order_create'),
    path('orders/list/', views.OrderListView.as_view(), name='order_list'),
    path('orders/tracking/', views.OrderTrackingView.as_view(), name='order_tracking'),
    path('analytics/overview/', views.AnalyticsOverviewView.as_view(), name='analytics_overview'),
    path('analytics/performance/', views.AnalyticsPerformanceView.as_view(), name='analytics_performance'),
    path('analytics/customer/', views.AnalyticsCustomerView.as_view(), name='analytics_customer'),
    path('analytics/service/', views.AnalyticsServiceView.as_view(), name='analytics_service'),
    path('analytics/revenue/', views.AnalyticsRevenueView.as_view(), name='analytics_revenue'),
    path('reports/daily/', views.ReportsDailyView.as_view(), name='reports_daily'),
    path('reports/customer/', views.ReportsCustomerView.as_view(), name='reports_customer'),
    path('reports/service/', views.ReportsServiceView.as_view(), name='reports_service'),
    path('reports/financial/', views.ReportsFinancialView.as_view(), name='reports_financial'),
    path('reports/custom/', views.ReportsCustomView.as_view(), name='reports_custom'),
    path('settings/general/', views.SettingsGeneralView.as_view(), name='settings_general'),
    path('settings/services/', views.SettingsServicesView.as_view(), name='settings_services'),
    path('settings/users/', views.SettingsUsersView.as_view(), name='settings_users'),
    path('settings/backup/', views.SettingsBackupView.as_view(), name='settings_backup'),
    re_path(r'^.*$', views.DashboardView.as_view()),
]

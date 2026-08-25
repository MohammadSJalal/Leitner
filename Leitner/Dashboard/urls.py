from django.urls import path

from Dashboard.views import DashboardView

app_name = "Dashboard"

urlpatterns = [
    path('', DashboardView.as_view(), name='dashboard'),
]
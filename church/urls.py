from django.urls import path
from . import views

app_name = "church"

urlpatterns = [
    path("dashboard/admin/", views.AdminDashboardView.as_view(), name="admin_dashboard"),
    path("dashboard/pastor/", views.PastorDashboardView.as_view(), name="pastor_dashboard"),
    path("dashboard/secretary/", views.SecretaryDashboardView.as_view(), name="secretary_dashboard"),
    path("dashboard/member/", views.MemberDashboardView.as_view(), name="member_dashboard"),
]

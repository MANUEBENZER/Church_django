from django.views.generic import TemplateView
from .mixins import RoleRequiredMixin


class AdminDashboardView(RoleRequiredMixin, TemplateView):
    role = "admin"
    template_name = "church/admin_dashboard.html"


class PastorDashboardView(RoleRequiredMixin, TemplateView):
    role = "pastor"
    template_name = "church/pastor_dashboard.html"


class SecretaryDashboardView(RoleRequiredMixin, TemplateView):
    role = "secretary"
    template_name = "church/secretary_dashboard.html"


class MemberDashboardView(RoleRequiredMixin, TemplateView):
    role = "member"
    template_name = "church/member_dashboard.html"

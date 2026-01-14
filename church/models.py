from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _

User = settings.AUTH_USER_MODEL


class Profile(models.Model):
    class Roles(models.TextChoices):
        ADMIN = "admin", _("Admin")
        PASTOR = "pastor", _("Pastor")
        SECRETARY = "secretary", _("Secretary")
        MEMBER = "member", _("Member")

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile"
    )
    role = models.CharField(max_length=20, choices=Roles.choices, default=Roles.MEMBER)
    phone = models.CharField(max_length=30, blank=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user.get_username()} ({self.get_role_display()})"

from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin


class RoleRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    """
    Sets `role` attribute on the view (one of 'admin', 'pastor', 'secretary', 'member').
    Access is granted if request.user.profile.role == role.
    """

    role = None  # override in subclasses

    def test_func(self):
        user = getattr(self.request, "user", None)
        if not user or not user.is_authenticated:
            return False
        profile = getattr(user, "profile", None)
        if not profile:
            return False
        return profile.role == self.role

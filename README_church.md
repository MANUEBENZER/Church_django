# Church app (scaffold)

Add this `church` app to your Django project to get role-based dashboards.

Quick setup:
1. In your project `settings.py` add `'church.apps.ChurchConfig'` to INSTALLED_APPS.
2. Ensure templates dir includes app templates (default Django setup will find app templates).
3. Run migrations:
   - python manage.py makemigrations church
   - python manage.py migrate
4. Create a superuser (optional):
   - python manage.py createsuperuser
5. Create or assign roles:
   - python manage.py assign_role <username> admin|pastor|secretary|member
6. Add URL include to your project `urls.py`:
   - path("", include("church.urls")) or mount under `church/` as you prefer.

Notes:
- The scaffold uses a simple Profile model with a role field. You can extend Profile with more church-specific models (Member, Service, Donation).
- RoleRequiredMixin is used to protect views; adapt to group/permission-based checks if needed.

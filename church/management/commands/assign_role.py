from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth import get_user_model
from church.models import Profile

User = get_user_model()


class Command(BaseCommand):
    help = "Assign a role to a user: python manage.py assign_role <username> <role>"

    def add_arguments(self, parser):
        parser.add_argument("username", type=str)
        parser.add_argument("role", type=str, choices=[r.value for r in Profile.Roles])

    def handle(self, *args, **options):
        username = options["username"]
        role = options["role"]
        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            raise CommandError(f"User '{username}' not found.")

        profile, _ = Profile.objects.get_or_create(user=user)
        profile.role = role
        profile.save()
        self.stdout.write(self.style.SUCCESS(f"Assigned role '{role}' to user '{username}'"))

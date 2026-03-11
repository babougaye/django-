from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission

class Command(BaseCommand):
    help = "Crée les rôles système par défaut"

    def handle(self, *args, **options):
        roles_permissions = {
            "Admin": [
                "add_user", "change_user", "delete_user", "view_user",
                "add_project", "change_project", "delete_project", "view_project",
                "add_notebook", "change_notebook", "delete_notebook", "view_notebook",
                "add_collaboration", "change_collaboration", "delete_collaboration", "view_collaboration",
                "add_rating", "change_rating", "delete_rating", "view_rating",
            ],
            "Étudiant": [
                "view_project", "view_notebook", "add_collaboration", "view_collaboration", "add_rating"
            ],
            "Chercheur": [
                "add_project", "change_project", "delete_project", "view_project",
                "add_notebook", "change_notebook", "delete_notebook", "view_notebook",
                "add_collaboration", "change_collaboration", "view_collaboration", "add_rating"
            ],
        }

        for role, perms in roles_permissions.items():
            group, created = Group.objects.get_or_create(name=role)
            for codename in perms:
                try:
                    perm = Permission.objects.get(codename=codename)
                    group.permissions.add(perm)
                except Permission.DoesNotExist:
                    self.stdout.write(self.style.WARNING(f"Permission {codename} n'existe pas"))
            self.stdout.write(self.style.SUCCESS(f"Rôle '{role}' créé avec {len(perms)} permissions"))
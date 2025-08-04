from django.core.management.base import BaseCommand
from django.db import transaction

from user.models import User


class Command(BaseCommand):
    help = "create superusers as defined in telegram group"

    def handle(self, *args, **kwargs):
        defined_users = [
            {"u": "09392511300", "p": "YC30bwU4qDykM8A2", "first_name": "Mohammad"},
            {"u": "09100571109", "p": "dHE6m572kuVH3Wny", "first_name": "Ali"},
            {"u": "09101379802", "p": "oD2F1ixG1lWI4ng5", "first_name": "Amir"},
            {
                "u": "tick_api",
                "p": "MaXdCqeuCqsUOOI0EcGKsdxsJ8Yc6qdOTp9iEvNg",
                "first_name": "Mohsen",
                "last_name": "Akbari Vafa",
            },
        ]

        usernames = list(map(lambda x: x["u"], defined_users))
        if User.objects.filter(username__in=usernames).exists():
            self.stderr.write("superusers already exists")
            return

        users: list[User] = []
        try:
            with transaction.atomic():
                for i in defined_users:
                    u = User()
                    u.is_active = True
                    u.is_staff = True
                    u.is_superuser = True
                    u.username = i["u"]
                    u.cellphone = i["u"]
                    u.set_password(i["p"])

                    users.append(u)

                if len(users) > 0:
                    User.objects.bulk_create(users, batch_size=len(users))
        except Exception as e:
            self.stderr.write(self.style.ERROR(str(e)))

        return

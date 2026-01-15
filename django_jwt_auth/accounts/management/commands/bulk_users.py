# accounts/management/commands/bulk_users.py
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User

class Command(BaseCommand):
    help = "Insert 10,000 users"

    def handle(self, *args, **kwargs):
        users = []
        for i in range(10000):
            email = f'user{i}@test.com'
            if not User.objects.filter(email=email).exists():
                users.append(User(
                    username=email,
                    email=email
                ))
        User.objects.bulk_create(users)
        self.stdout.write(self.style.SUCCESS("10,000 users inserted successfully"))

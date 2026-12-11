from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from accounts.models import Profile
from posts.models import Post, Comment


class Command(BaseCommand):
    help = "Seed fictional Web Shield lab data"

    def handle(self, *args, **options):
        users = {}
        for name, email, password, staff in [
            ("user01", "user01@example.test", "User01-pass!", False),
            ("user02", "user02@example.test", "User02-pass!", False),
            ("admin", "admin@example.test", "Admin01-pass!", True),
        ]:
            user, _ = User.objects.get_or_create(
                username=name, defaults={"email": email, "is_staff": staff}
            )
            user.email, user.is_staff = email, staff
            user.set_password(password)
            user.save()
            Profile.objects.get_or_create(user=user, defaults={"display_name": name})
            users[name] = user
        post, _ = Post.objects.get_or_create(
            title="Welcome to Web Shield",
            defaults={
                "author": users["admin"],
                "body": "A fictional post for security testing.",
            },
        )
        Comment.objects.get_or_create(
            post=post, author=users["user01"], body="A sample comment."
        )
        self.stdout.write(
            self.style.SUCCESS("Seeded fictional users, post, and comment.")
        )

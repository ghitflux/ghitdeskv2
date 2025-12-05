from django.contrib.auth.models import AbstractUser
from django.db import models

from apps.organizations.models import Organization


class User(AbstractUser):
    ROLE_CHOICES = (
        ("admin", "Admin"),
        ("agent", "Agent"),
        ("customer", "Customer"),
    )

    organization = models.ForeignKey(Organization, related_name="users", on_delete=models.CASCADE, null=True, blank=True)
    avatar = models.URLField(blank=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="agent")

    class Meta:
        db_table = "users"

    def __str__(self) -> str:
        return self.get_full_name() or self.username

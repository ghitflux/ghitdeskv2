import uuid

from django.contrib.postgres.fields import ArrayField
from django.db import models

from apps.common.choices import ChannelType


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Contact(TimeStampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=50, blank=True)
    avatar = models.URLField(blank=True)
    document = models.CharField(max_length=50, blank=True)
    primary_channel = models.CharField(max_length=32, choices=ChannelType.choices, default=ChannelType.WHATSAPP)
    last_interaction = models.DateTimeField(null=True, blank=True)
    tags = ArrayField(models.CharField(max_length=50), blank=True, default=list)
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=0)
    company = models.CharField(max_length=150, blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self) -> str:
        return self.name

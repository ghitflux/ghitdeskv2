import uuid

from django.conf import settings
from django.db import models

from apps.common.choices import EventStatus, EventType


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Event(TimeStampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    type = models.CharField(max_length=32, choices=EventType.choices)
    status = models.CharField(max_length=16, choices=EventStatus.choices, default=EventStatus.SCHEDULED)
    related_ticket = models.ForeignKey("tickets.Ticket", related_name="events", on_delete=models.SET_NULL, null=True, blank=True)
    participants = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name="events", blank=True)

    class Meta:
        ordering = ["start_time"]

    def __str__(self) -> str:
        return self.title

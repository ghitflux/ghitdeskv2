import uuid

from django.conf import settings
from django.contrib.postgres.fields import ArrayField
from django.db import models

from apps.common.choices import ChannelType, Priority, TicketStatus


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Ticket(TimeStampedModel):
    SLA_CHOICES = (("ok", "ok"), ("attention", "attention"), ("overdue", "overdue"))

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    subject = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=32, choices=TicketStatus.choices, default=TicketStatus.OPEN)
    priority = models.CharField(max_length=32, choices=Priority.choices, default=Priority.MEDIUM)
    channel = models.CharField(max_length=32, choices=ChannelType.choices)
    customer = models.ForeignKey("contacts.Contact", related_name="tickets", on_delete=models.SET_NULL, null=True)
    assignee = models.ForeignKey(settings.AUTH_USER_MODEL, related_name="tickets", on_delete=models.SET_NULL, null=True, blank=True)
    tags = ArrayField(models.CharField(max_length=50), blank=True, default=list)
    unread_count = models.PositiveIntegerField(default=0)
    sla_status = models.CharField(max_length=20, choices=SLA_CHOICES, default="ok")
    last_message_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.subject} ({self.get_status_display()})"


class Conversation(TimeStampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    contact = models.ForeignKey("contacts.Contact", related_name="conversations", on_delete=models.CASCADE)
    ticket = models.ForeignKey(Ticket, related_name="conversations", on_delete=models.SET_NULL, null=True, blank=True)
    subject = models.CharField(max_length=255, blank=True)
    channel = models.CharField(max_length=32, choices=ChannelType.choices)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return self.subject or f"Conversation with {self.contact}"


class Message(TimeStampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    conversation = models.ForeignKey(Conversation, related_name="messages", on_delete=models.CASCADE)
    sender_user = models.ForeignKey(settings.AUTH_USER_MODEL, related_name="sent_messages", on_delete=models.SET_NULL, null=True, blank=True)
    sender_contact = models.ForeignKey("contacts.Contact", related_name="sent_messages", on_delete=models.SET_NULL, null=True, blank=True)
    content = models.TextField()
    is_internal = models.BooleanField(default=False)
    attachments = ArrayField(models.URLField(max_length=500), blank=True, default=list)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["timestamp"]

    def __str__(self) -> str:
        return f"Msg {self.id} - {self.conversation_id}"

from django.contrib.auth import get_user_model
from rest_framework import serializers

from apps.contacts.models import Contact
from apps.contacts.serializers import ContactSerializer
from apps.accounts.serializers import UserSerializer
from .models import Conversation, Message, Ticket

User = get_user_model()


class MessageSerializer(serializers.ModelSerializer):
    sender_type = serializers.SerializerMethodField()

    class Meta:
        model = Message
        fields = [
            "id",
            "conversation",
            "sender_user",
            "sender_contact",
            "sender_type",
            "content",
            "timestamp",
            "is_internal",
            "attachments",
        ]
        read_only_fields = ["id", "timestamp", "sender_type"]

    def get_sender_type(self, obj):
        if obj.sender_user_id:
            return "agent"
        if obj.sender_contact_id:
            return "customer"
        return "system"


class ConversationSerializer(serializers.ModelSerializer):
    contact = ContactSerializer(read_only=True)
    contact_id = serializers.PrimaryKeyRelatedField(queryset=Contact.objects.all(), source="contact", write_only=True)
    ticket_id = serializers.PrimaryKeyRelatedField(queryset=Ticket.objects.all(), source="ticket", allow_null=True, required=False, write_only=True)
    messages = MessageSerializer(many=True, read_only=True)

    class Meta:
        model = Conversation
        fields = [
            "id",
            "contact",
            "contact_id",
            "ticket",
            "ticket_id",
            "subject",
            "channel",
            "messages",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at", "ticket"]


class TicketSerializer(serializers.ModelSerializer):
    customer = ContactSerializer(read_only=True)
    customer_id = serializers.PrimaryKeyRelatedField(queryset=Contact.objects.all(), source="customer", allow_null=True, required=False, write_only=True)
    assignee = UserSerializer(read_only=True)
    assignee_id = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), source="assignee", allow_null=True, required=False, write_only=True)
    messages = serializers.SerializerMethodField()

    class Meta:
        model = Ticket
        fields = [
            "id",
            "subject",
            "description",
            "status",
            "priority",
            "channel",
            "customer",
            "customer_id",
            "assignee",
            "assignee_id",
            "tags",
            "unread_count",
            "sla_status",
            "last_message_at",
            "messages",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "messages", "created_at", "updated_at"]

    def get_messages(self, obj):
        qs = Message.objects.filter(conversation__ticket=obj).order_by("timestamp")
        return MessageSerializer(qs, many=True).data

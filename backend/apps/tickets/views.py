from django.utils import timezone
from rest_framework import permissions, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Conversation, Message, Ticket
from .serializers import ConversationSerializer, MessageSerializer, TicketSerializer
from apps.common.choices import TicketStatus
from apps.tasks.models import Task
from apps.common.choices import TaskStatus


class TicketViewSet(viewsets.ModelViewSet):
    serializer_class = TicketSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        qs = Ticket.objects.select_related("customer", "assignee").all()
        status_param = self.request.query_params.get("status")
        priority_param = self.request.query_params.get("priority")
        channel_param = self.request.query_params.get("channel")
        assignee_param = self.request.query_params.get("assignee")

        if status_param:
            qs = qs.filter(status=status_param)
        if priority_param:
            qs = qs.filter(priority=priority_param)
        if channel_param:
            qs = qs.filter(channel=channel_param)
        if assignee_param:
            qs = qs.filter(assignee_id=assignee_param)
        return qs

    @action(detail=True, methods=["post"])
    def add_message(self, request, pk=None):
        ticket = self.get_object()
        conversation = ticket.conversations.first()
        if not conversation:
            conversation = Conversation.objects.create(
                ticket=ticket,
                contact=ticket.customer,
                subject=ticket.subject,
                channel=ticket.channel,
            )
        serializer = MessageSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        message = serializer.save(conversation=conversation)
        ticket.last_message_at = timezone.now()
        ticket.save(update_fields=["last_message_at"])
        return Response(MessageSerializer(message).data, status=201)

    @action(detail=False, methods=["get"], url_path="metrics/summary")
    def metrics(self, request):
        tickets = self.get_queryset()
        tasks = Task.objects.all()
        tickets_by_status = {status: tickets.filter(status=status).count() for status, _ in TicketStatus.choices}
        tasks_by_status = {status: tasks.filter(status=status).count() for status, _ in TaskStatus.choices}
        return Response(
            {
                "total_tickets": tickets.count(),
                "tickets_by_status": tickets_by_status,
                "tasks_by_status": tasks_by_status,
                "open_tasks": tasks.exclude(status=TaskStatus.DONE).count(),
            }
        )


class ConversationViewSet(viewsets.ModelViewSet):
    serializer_class = ConversationSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = Conversation.objects.select_related("contact", "ticket").prefetch_related("messages")

    def get_queryset(self):
        qs = super().get_queryset()
        contact_id = self.request.query_params.get("contact")
        ticket_id = self.request.query_params.get("ticket")
        if contact_id:
            qs = qs.filter(contact_id=contact_id)
        if ticket_id:
            qs = qs.filter(ticket_id=ticket_id)
        return qs


class MessageViewSet(viewsets.ModelViewSet):
    serializer_class = MessageSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = Message.objects.select_related("conversation")

    def perform_create(self, serializer):
        message = serializer.save()
        ticket = message.conversation.ticket
        if ticket:
            ticket.last_message_at = message.timestamp
            ticket.save(update_fields=["last_message_at"])
        return message

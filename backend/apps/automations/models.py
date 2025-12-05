import uuid

from django.conf import settings
from django.db import models

from apps.common.choices import NodeType


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Flow(TimeStampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, related_name="flows", on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return self.name


class FlowNode(TimeStampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    flow = models.ForeignKey(Flow, related_name="nodes", on_delete=models.CASCADE)
    type = models.CharField(max_length=32, choices=NodeType.choices)
    label = models.CharField(max_length=150, blank=True)
    config = models.JSONField(default=dict, blank=True)
    position_x = models.FloatField(default=0)
    position_y = models.FloatField(default=0)

    class Meta:
        ordering = ["created_at"]

    def __str__(self) -> str:
        return f"{self.type} - {self.label or self.id}"


class FlowConnection(TimeStampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    flow = models.ForeignKey(Flow, related_name="connections", on_delete=models.CASCADE)
    from_node = models.ForeignKey(FlowNode, related_name="connections_from", on_delete=models.CASCADE)
    to_node = models.ForeignKey(FlowNode, related_name="connections_to", on_delete=models.CASCADE)
    label = models.CharField(max_length=100, blank=True)

    class Meta:
        ordering = ["created_at"]

    def __str__(self) -> str:
        return f"{self.from_node_id} -> {self.to_node_id}"

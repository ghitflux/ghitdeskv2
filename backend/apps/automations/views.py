from rest_framework import permissions, viewsets

from .models import Flow, FlowConnection, FlowNode
from .serializers import FlowConnectionSerializer, FlowNodeSerializer, FlowSerializer


class FlowViewSet(viewsets.ModelViewSet):
    serializer_class = FlowSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = Flow.objects.prefetch_related("nodes", "connections").all()


class FlowNodeViewSet(viewsets.ModelViewSet):
    serializer_class = FlowNodeSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = FlowNode.objects.select_related("flow").all()

    def get_queryset(self):
        qs = super().get_queryset()
        flow_id = self.request.query_params.get("flow")
        if flow_id:
            qs = qs.filter(flow_id=flow_id)
        return qs


class FlowConnectionViewSet(viewsets.ModelViewSet):
    serializer_class = FlowConnectionSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = FlowConnection.objects.select_related("flow", "from_node", "to_node").all()

    def get_queryset(self):
        qs = super().get_queryset()
        flow_id = self.request.query_params.get("flow")
        if flow_id:
            qs = qs.filter(flow_id=flow_id)
        return qs

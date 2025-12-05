from rest_framework import permissions, viewsets

from .models import Subtask, Task
from .serializers import SubtaskSerializer, TaskSerializer


class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = Task.objects.prefetch_related("subtasks", "assignees").all()

    def get_queryset(self):
        qs = super().get_queryset()
        status_param = self.request.query_params.get("status")
        priority_param = self.request.query_params.get("priority")
        assignee_param = self.request.query_params.get("assignee")
        if status_param:
            qs = qs.filter(status=status_param)
        if priority_param:
            qs = qs.filter(priority=priority_param)
        if assignee_param:
            qs = qs.filter(assignees__id=assignee_param)
        return qs


class SubtaskViewSet(viewsets.ModelViewSet):
    serializer_class = SubtaskSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = Subtask.objects.select_related("task").all()

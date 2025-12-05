from django.contrib.auth import get_user_model
from rest_framework import serializers

from .models import Subtask, Task
from apps.accounts.serializers import UserSerializer

User = get_user_model()


class SubtaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subtask
        fields = ["id", "task", "title", "completed"]
        read_only_fields = ["id", "task"]


class TaskSerializer(serializers.ModelSerializer):
    assignees = UserSerializer(many=True, read_only=True)
    assignee_ids = serializers.PrimaryKeyRelatedField(many=True, queryset=User.objects.all(), source="assignees", write_only=True, required=False)
    subtasks = SubtaskSerializer(many=True, required=False)
    checklist = serializers.SerializerMethodField()
    progress = serializers.SerializerMethodField()

    class Meta:
        model = Task
        fields = [
            "id",
            "title",
            "description",
            "status",
            "priority",
            "tags",
            "due_date",
            "project",
            "attachments_count",
            "comments_count",
            "assignees",
            "assignee_ids",
            "subtasks",
            "checklist",
            "progress",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "assignees", "checklist", "progress", "created_at", "updated_at"]

    def get_checklist(self, obj):
        return {"total": obj.checklist_total, "completed": obj.checklist_completed}

    def get_progress(self, obj):
        return obj.progress

    def create(self, validated_data):
        subtask_data = validated_data.pop("subtasks", [])
        assignees = validated_data.pop("assignees", [])
        task = Task.objects.create(**validated_data)
        if assignees:
            task.assignees.set(assignees)
        self._sync_subtasks(task, subtask_data)
        return task

    def update(self, instance, validated_data):
        subtask_data = validated_data.pop("subtasks", None)
        assignees = validated_data.pop("assignees", None)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()

        if assignees is not None:
            instance.assignees.set(assignees)
        if subtask_data is not None:
            self._sync_subtasks(instance, subtask_data)
        return instance

    def _sync_subtasks(self, task, subtask_data):
        existing = {str(s.id): s for s in task.subtasks.all()}
        for item in subtask_data:
            sub_id = str(item.get("id")) if item.get("id") else None
            if sub_id and sub_id in existing:
                sub = existing[sub_id]
                sub.title = item.get("title", sub.title)
                sub.completed = item.get("completed", sub.completed)
                sub.save()
            else:
                Subtask.objects.create(task=task, title=item.get("title", ""), completed=item.get("completed", False))

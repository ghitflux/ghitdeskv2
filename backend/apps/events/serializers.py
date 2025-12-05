from django.contrib.auth import get_user_model
from rest_framework import serializers

from apps.accounts.serializers import UserSerializer
from .models import Event

User = get_user_model()


class EventSerializer(serializers.ModelSerializer):
    participants = UserSerializer(many=True, read_only=True)
    participant_ids = serializers.PrimaryKeyRelatedField(many=True, queryset=User.objects.all(), source="participants", write_only=True, required=False)

    class Meta:
        model = Event
        fields = [
            "id",
            "title",
            "description",
            "start_time",
            "end_time",
            "type",
            "status",
            "related_ticket",
            "participants",
            "participant_ids",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "participants", "created_at", "updated_at"]

    def create(self, validated_data):
        participants = validated_data.pop("participants", [])
        event = Event.objects.create(**validated_data)
        if participants:
            event.participants.set(participants)
        return event

    def update(self, instance, validated_data):
        participants = validated_data.pop("participants", None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        if participants is not None:
            instance.participants.set(participants)
        return instance

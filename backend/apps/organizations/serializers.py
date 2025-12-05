from rest_framework import serializers

from .models import Domain, Organization


class OrganizationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Organization
        fields = ["id", "name", "slug", "schema_name", "plan", "paid_until", "created_at", "updated_at"]
        read_only_fields = ["id", "created_at", "updated_at", "schema_name"]

    def create(self, validated_data):
        # Ensure schema_name follows slug for clarity
        slug = validated_data.get("slug")
        validated_data["schema_name"] = slug
        return super().create(validated_data)


class DomainSerializer(serializers.ModelSerializer):
    class Meta:
        model = Domain
        fields = ["id", "domain", "tenant", "is_primary"]
        read_only_fields = ["id"]

from rest_framework import serializers

from .models import Flow, FlowConnection, FlowNode


class FlowNodeSerializer(serializers.ModelSerializer):
    data = serializers.DictField(source="config", required=False)

    class Meta:
        model = FlowNode
        fields = ["id", "flow", "type", "label", "data", "position_x", "position_y", "created_at", "updated_at"]
        read_only_fields = ["id", "created_at", "updated_at"]


class FlowConnectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = FlowConnection
        fields = ["id", "flow", "from_node", "to_node", "label", "created_at", "updated_at"]
        read_only_fields = ["id", "created_at", "updated_at"]


class FlowSerializer(serializers.ModelSerializer):
    nodes = FlowNodeSerializer(many=True, required=False)
    connections = FlowConnectionSerializer(many=True, required=False)

    class Meta:
        model = Flow
        fields = ["id", "name", "description", "is_active", "created_by", "nodes", "connections", "created_at", "updated_at"]
        read_only_fields = ["id", "created_at", "updated_at"]

    def create(self, validated_data):
        nodes_data = validated_data.pop("nodes", [])
        connections_data = validated_data.pop("connections", [])
        flow = Flow.objects.create(**validated_data)
        self._create_children(flow, nodes_data, connections_data)
        return flow

    def update(self, instance, validated_data):
        nodes_data = validated_data.pop("nodes", None)
        connections_data = validated_data.pop("connections", None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        if nodes_data is not None or connections_data is not None:
            self._reset_children(instance, nodes_data or [], connections_data or [])
        return instance

    def _create_children(self, flow, nodes_data, connections_data):
        node_map = {}
        for node in nodes_data:
            n = FlowNode.objects.create(
                flow=flow,
                type=node.get("type"),
                label=node.get("label", ""),
                config=node.get("config") or node.get("data") or {},
                position_x=node.get("position_x", 0),
                position_y=node.get("position_y", 0),
            )
            node_map[str(node.get("id") or n.id)] = n

        for conn in connections_data:
            from_node = node_map.get(str(conn.get("from_node") or conn.get("from")))
            to_node = node_map.get(str(conn.get("to_node") or conn.get("to")))
            if from_node and to_node:
                FlowConnection.objects.create(flow=flow, from_node=from_node, to_node=to_node, label=conn.get("label", ""))

    def _reset_children(self, flow, nodes_data, connections_data):
        flow.nodes.all().delete()
        flow.connections.all().delete()
        self._create_children(flow, nodes_data, connections_data)

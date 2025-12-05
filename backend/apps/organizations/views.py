from django_tenants.utils import get_public_schema_name
from rest_framework import permissions, viewsets
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response

from .models import Domain, Organization
from .serializers import DomainSerializer, OrganizationSerializer


class OrganizationViewSet(viewsets.ModelViewSet):
    serializer_class = OrganizationSerializer
    permission_classes = [permissions.IsAdminUser]
    queryset = Organization.objects.all()


class DomainViewSet(viewsets.ModelViewSet):
    serializer_class = DomainSerializer
    permission_classes = [permissions.IsAdminUser]
    queryset = Domain.objects.select_related("tenant").all()


@api_view(["POST"])
@permission_classes([permissions.AllowAny])
def create_tenant(request):
    """
    Helper endpoint to create an organization + domain + schema in one shot.
    """

    serializer = OrganizationSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    organization = serializer.save()

    domain_name = request.data.get("domain")
    if not domain_name:
        # Fallback domain pattern for local use
        host = request.get_host().split(":")[0]
        domain_name = f"{organization.slug}.{host}" if host and host != "testserver" else f"{organization.slug}.localhost"

    Domain.objects.create(domain=domain_name, tenant=organization, is_primary=True)

    payload = serializer.data | {"domain": domain_name, "public_schema": get_public_schema_name()}
    return Response(payload, status=201)

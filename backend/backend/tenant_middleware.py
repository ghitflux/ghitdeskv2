from django.http import Http404
from django_tenants.middleware.main import TenantMainMiddleware
from django_tenants.utils import get_public_schema_name, get_tenant_model


class TenantRoutingMiddleware(TenantMainMiddleware):
    """
    Resolves tenant primarily by subdomain but allows a dev-friendly X-Tenant header.
    """

    def get_tenant(self, request):
        override_schema = request.headers.get("X-Tenant") or request.META.get("HTTP_X_TENANT")
        tenant_model = get_tenant_model()

        if override_schema:
            tenant = tenant_model.objects.filter(schema_name=override_schema).first()
            if tenant:
                return tenant

        try:
            return super().get_tenant(request)
        except Http404:
            # Fallback to public to avoid 500s in local environments
            public_schema_name = get_public_schema_name()
            return tenant_model.objects.get(schema_name=public_schema_name)

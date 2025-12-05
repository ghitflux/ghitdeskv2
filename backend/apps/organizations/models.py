from django.db import models
from django_tenants.models import DomainMixin, TenantMixin


class Organization(TenantMixin):
    """
    Tenant model stored in the public schema. Each org gets its own schema.
    """

    name = models.CharField(max_length=150)
    slug = models.SlugField(unique=True)
    plan = models.CharField(max_length=50, default="starter")
    paid_until = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    auto_create_schema = True

    class Meta:
        db_table = "organizations"

    def __str__(self) -> str:
        return self.name


class Domain(DomainMixin):
    class Meta:
        db_table = "domains"

    def __str__(self) -> str:
        return self.domain

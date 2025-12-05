from django.db.models import Q
from rest_framework import permissions, viewsets

from .models import Contact
from .serializers import ContactSerializer


class ContactViewSet(viewsets.ModelViewSet):
    serializer_class = ContactSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = Contact.objects.all()

    def get_queryset(self):
        qs = super().get_queryset()
        search = self.request.query_params.get("q")
        channel = self.request.query_params.get("channel")
        if search:
            qs = qs.filter(Q(name__icontains=search) | Q(email__icontains=search) | Q(phone__icontains=search))
        if channel:
            qs = qs.filter(primary_channel=channel)
        return qs

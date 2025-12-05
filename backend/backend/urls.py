from django.contrib import admin
from django.urls import include, path
from rest_framework import routers
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from apps.accounts.views import CurrentUserView, UserViewSet
from apps.organizations.views import DomainViewSet, OrganizationViewSet, create_tenant
from apps.tickets.views import ConversationViewSet, MessageViewSet, TicketViewSet
from apps.tasks.views import SubtaskViewSet, TaskViewSet
from apps.contacts.views import ContactViewSet
from apps.events.views import EventViewSet
from apps.automations.views import FlowConnectionViewSet, FlowNodeViewSet, FlowViewSet

router = routers.DefaultRouter()
router.register(r"auth/users", UserViewSet, basename="user")
router.register(r"organizations", OrganizationViewSet, basename="organization")
router.register(r"domains", DomainViewSet, basename="domain")
router.register(r"tickets", TicketViewSet, basename="ticket")
router.register(r"conversations", ConversationViewSet, basename="conversation")
router.register(r"messages", MessageViewSet, basename="message")
router.register(r"tasks", TaskViewSet, basename="task")
router.register(r"subtasks", SubtaskViewSet, basename="subtask")
router.register(r"contacts", ContactViewSet, basename="contact")
router.register(r"events", EventViewSet, basename="event")
router.register(r"automations/flows", FlowViewSet, basename="flow")
router.register(r"automations/nodes", FlowNodeViewSet, basename="flow-node")
router.register(r"automations/connections", FlowConnectionViewSet, basename="flow-connection")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),
    path("api/auth/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/auth/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("api/auth/me/", CurrentUserView.as_view(), name="current_user"),
    path("api/tenants/create/", create_tenant, name="create_tenant"),
]


from django.urls import path

from .views import OrganizerAnalyticsAPIView


urlpatterns = [
    path(
        'organizer/',
        OrganizerAnalyticsAPIView.as_view(),
        name='organizer-analytics'
    ),
]

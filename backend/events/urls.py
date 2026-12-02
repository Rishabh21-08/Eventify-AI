
from django.urls import path
from .views import (
    EventListAPIView,
    EventCreateAPIView,
    EventDetailAPIView,
    EventUpdateAPIView,
    EventDeleteAPIView
)


urlpatterns = [
    path('', EventListAPIView.as_view(), name='event-list'),
    path('create/', EventCreateAPIView.as_view(), name='event-create'),
    path('<int:pk>/', EventDetailAPIView.as_view(), name='event-detail'),
    path('<int:pk>/update/', EventUpdateAPIView.as_view(), name='event-update'),
    path('<int:pk>/delete/', EventDeleteAPIView.as_view(), name='event-delete'),
]

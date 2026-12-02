
from rest_framework import generics
from rest_framework.filters import SearchFilter
from rest_framework.permissions import IsAuthenticated

from .models import Event
from .serializers import EventSerializer
from .permissions import IsOrganizer


class EventListAPIView(generics.ListAPIView):

    serializer_class = EventSerializer

    filter_backends = [SearchFilter]
    search_fields = ['title', 'city', 'venue', 'category']

    def get_queryset(self):
        queryset = Event.objects.filter(
            status='PUBLISHED'
        ).order_by('-created_at')

        category = self.request.query_params.get('category')
        city = self.request.query_params.get('city')

        if category:
            queryset = queryset.filter(category__iexact=category)

        if city:
            queryset = queryset.filter(city__icontains=city)

        return queryset


class EventCreateAPIView(generics.CreateAPIView):

    queryset = Event.objects.all()
    serializer_class = EventSerializer

    permission_classes = [IsAuthenticated, IsOrganizer]

    def perform_create(self, serializer):
        serializer.save(organizer=self.request.user)

class EventDetailAPIView(generics.RetrieveAPIView):

    serializer_class = EventSerializer

    queryset = Event.objects.filter(status='PUBLISHED')

from rest_framework.exceptions import PermissionDenied


class EventUpdateAPIView(generics.UpdateAPIView):

    serializer_class = EventSerializer
    queryset = Event.objects.all()

    permission_classes = [IsAuthenticated, IsOrganizer]

    def get_object(self):
        event = super().get_object()

        if event.organizer != self.request.user:
            raise PermissionDenied(
                "You can only update your own events."
            )

        return event

class EventDeleteAPIView(generics.DestroyAPIView):

    serializer_class = EventSerializer
    queryset = Event.objects.all()

    permission_classes = [IsAuthenticated, IsOrganizer]

    def get_object(self):
        event = super().get_object()

        if event.organizer != self.request.user:
            raise PermissionDenied(
                "You can only delete your own events."
            )

        return event

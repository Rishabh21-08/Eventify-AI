
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Notification
from .serializers import NotificationSerializer


class NotificationListAPIView(generics.ListAPIView):

    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(
            user=self.request.user
        ).order_by('-created_at')

from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework import status


class NotificationMarkReadAPIView(generics.UpdateAPIView):

    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(
            user=self.request.user
        )

    def update(self, request, *args, **kwargs):

        notification = self.get_object()

        if notification.is_read:
            raise ValidationError(
                "This notification is already marked as read."
            )

        notification.is_read = True
        notification.save(update_fields=['is_read'])

        return Response(
            {
                "message": "Notification marked as read."
            },
            status=status.HTTP_200_OK
        )

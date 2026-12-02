
from django.db.models import Sum
from rest_framework import generics
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated

from .models import Booking
from .serializers import BookingSerializer


class BookingCreateAPIView(generics.CreateAPIView):

    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):

        event = serializer.validated_data['event']
        quantity = serializer.validated_data['quantity']

        if event.status != 'PUBLISHED':
            raise ValidationError(
                "You can only book published events."
            )

        booked_tickets = Booking.objects.filter(
            event=event
        ).exclude(
            booking_status='CANCELLED'
        ).aggregate(
            total=Sum('quantity')
        )['total'] or 0

        available_tickets = event.total_tickets - booked_tickets

        if quantity > available_tickets:
            raise ValidationError(
                "Not enough tickets are available."
            )

        total_amount = event.ticket_price * quantity

        serializer.save(
            user=self.request.user,
            total_amount=total_amount
        )

class BookingListAPIView(generics.ListAPIView):

    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Booking.objects.filter(
            user=self.request.user
        ).order_by('-booked_at')

class BookingDetailAPIView(generics.RetrieveAPIView):

    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Booking.objects.filter(
            user=self.request.user
        )

from rest_framework import status
from rest_framework.response import Response


class BookingCancelAPIView(generics.UpdateAPIView):

    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Booking.objects.filter(
            user=self.request.user
        )

    def update(self, request, *args, **kwargs):

        booking = self.get_object()

        if booking.booking_status == 'CANCELLED':
            raise ValidationError(
                "This booking is already cancelled."
            )

        if booking.payment_status == 'PAID':
            raise ValidationError(
                "Paid bookings require a refund process before cancellation."
            )

        booking.booking_status = 'CANCELLED'
        booking.save(update_fields=['booking_status'])

        return Response(
            {
                "message": "Booking cancelled successfully."
            },
            status=status.HTTP_200_OK
        )


from rest_framework import serializers
from .models import Ticket


class TicketSerializer(serializers.ModelSerializer):

    booking_reference = serializers.CharField(
        source='booking.booking_reference',
        read_only=True
    )

    event_title = serializers.CharField(
        source='booking.event.title',
        read_only=True
    )

    class Meta:
        model = Ticket

        fields = [
            'id',
            'ticket_id',
            'booking',
            'booking_reference',
            'event_title',
            'qr_code',
            'is_checked_in',
            'checked_in_at',
            'created_at',
        ]

        read_only_fields = fields

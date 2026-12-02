
from rest_framework import serializers
from .models import Booking


class BookingSerializer(serializers.ModelSerializer):

    event_title = serializers.CharField(
        source='event.title',
        read_only=True
    )

    class Meta:
        model = Booking

        fields = [
            'id',
            'booking_reference',
            'user',
            'event',
            'event_title',
            'quantity',
            'total_amount',
            'booking_status',
            'payment_status',
            'booked_at',
        ]

        read_only_fields = [
            'id',
            'booking_reference',
            'user',
            'event_title',
            'total_amount',
            'booking_status',
            'payment_status',
            'booked_at',
        ]


from rest_framework import serializers
from .models import Event


class EventSerializer(serializers.ModelSerializer):

    organizer_name = serializers.CharField(
        source='organizer.username',
        read_only=True
    )

    class Meta:
        model = Event

        fields = [
            'id',
            'organizer',
            'organizer_name',
            'title',
            'description',
            'category',
            'event_date',
            'venue',
            'city',
            'ticket_price',
            'total_tickets',
            'banner',
            'status',
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'organizer',
            'organizer_name',
            'created_at',
            'updated_at',
        ]

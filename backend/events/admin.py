
from django.contrib import admin
from .models import Event


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'category',
        'organizer',
        'event_date',
        'city',
        'ticket_price',
        'status',
    )

    list_filter = (
        'category',
        'status',
        'city',
    )

    search_fields = (
        'title',
        'city',
        'organizer__username',
    )

    ordering = ('-created_at',)

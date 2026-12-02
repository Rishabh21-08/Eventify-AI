
from django.contrib import admin
from .models import Ticket


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):

    list_display = (
        'ticket_id',
        'booking',
        'is_checked_in',
        'checked_in_at',
        'created_at',
    )

    list_filter = (
        'is_checked_in',
        'created_at',
    )

    search_fields = (
        'ticket_id',
        'booking__booking_reference',
        'booking__user__username',
    )

    readonly_fields = (
        'ticket_id',
        'created_at',
    )

    ordering = ('-created_at',)

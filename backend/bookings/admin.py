
from django.contrib import admin
from .models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):

    list_display = (
        'booking_reference',
        'user',
        'event',
        'quantity',
        'total_amount',
        'booking_status',
        'payment_status',
        'booked_at',
    )

    list_filter = (
        'booking_status',
        'payment_status',
        'booked_at',
    )

    search_fields = (
        'booking_reference',
        'user__username',
        'event__title',
    )

    readonly_fields = (
        'booking_reference',
        'booked_at',
    )

    ordering = ('-booked_at',)

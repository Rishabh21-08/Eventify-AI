
import uuid
from django.db import models


class Ticket(models.Model):

    ticket_id = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True
    )

    booking = models.ForeignKey(
        'bookings.Booking',
        on_delete=models.CASCADE,
        related_name='tickets'
    )

    qr_code = models.ImageField(
        upload_to='ticket_qrcodes/',
        blank=True,
        null=True
    )

    is_checked_in = models.BooleanField(default=False)

    checked_in_at = models.DateTimeField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Ticket {self.ticket_id}"

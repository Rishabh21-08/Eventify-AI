
from django.db import models
from django.conf import settings


class Event(models.Model):

    CATEGORY_CHOICES = [
        ('TECHNOLOGY', 'Technology'),
        ('MUSIC', 'Music'),
        ('SPORTS', 'Sports'),
        ('EDUCATION', 'Education'),
        ('BUSINESS', 'Business'),
        ('ART', 'Art & Culture'),
        ('OTHER', 'Other'),
    ]

    STATUS_CHOICES = [
        ('DRAFT', 'Draft'),
        ('PUBLISHED', 'Published'),
        ('CANCELLED', 'Cancelled'),
    ]

    organizer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='organized_events'
    )

    title = models.CharField(max_length=200)
    description = models.TextField()

    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES
    )

    event_date = models.DateTimeField()
    venue = models.CharField(max_length=255)
    city = models.CharField(max_length=100)

    ticket_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    total_tickets = models.PositiveIntegerField(default=0)

    banner = models.ImageField(
        upload_to='event_banners/',
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='DRAFT'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

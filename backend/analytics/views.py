
from django.db.models import Sum, Count
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from events.models import Event
from bookings.models import Booking


class OrganizerAnalyticsAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        if request.user.role != 'ORGANIZER':
            return Response(
                {"detail": "Only organizers can access analytics."},
                status=403
            )

        events = Event.objects.filter(
            organizer=request.user
        )

        bookings = Booking.objects.filter(
            event__organizer=request.user
        )

        total_events = events.count()

        total_bookings = bookings.count()

        total_tickets_sold = bookings.exclude(
            booking_status='CANCELLED'
        ).aggregate(
            total=Sum('quantity')
        )['total'] or 0

        total_revenue = bookings.filter(
            payment_status='PAID'
        ).aggregate(
            total=Sum('total_amount')
        )['total'] or 0

        return Response({
            "total_events": total_events,
            "total_bookings": total_bookings,
            "total_tickets_sold": total_tickets_sold,
            "total_revenue": total_revenue
        })

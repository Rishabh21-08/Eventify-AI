
from django.contrib import admin
from django.urls import path, include


urlpatterns = [
    path('admin/', admin.site.urls),

    path('api/events/', include('events.urls')),

    path('api/accounts/', include('accounts.urls')),

    path('api/bookings/', include('bookings.urls')),

    path('api/tickets/', include('tickets.urls')),

    path('api/notifications/', include('notifications.urls')),
    path('api/analytics/', include('analytics.urls')),
]

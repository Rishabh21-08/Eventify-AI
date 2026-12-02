
from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)

from .views import (
    UserRegistrationAPIView,
    UserProfileAPIView
)


urlpatterns = [
    path('register/', UserRegistrationAPIView.as_view(), name='register'),

    path('login/', TokenObtainPairView.as_view(), name='login'),

    path('token/refresh/', TokenRefreshView.as_view(), name='token-refresh'),

    path('profile/', UserProfileAPIView.as_view(), name='profile'),
]

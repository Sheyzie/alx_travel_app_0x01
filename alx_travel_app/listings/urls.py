from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import BookingViewset, ListingViewset


router = DefaultRouter()
router.register(r'bookings', BookingViewset, basename='bookings')
router.register(r'listings', ListingViewset, basename='listings')

urlpatterns = [
    path('', include(router.urls)),
]
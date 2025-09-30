from rest_framework import viewsets

from .serializers import ListingsSerializer, BookingSerializer
from .models import Listings, Booking


class ListingViewset(viewsets.ModelViewSet):
    queryset = Listings.objects.all()
    serializer_class = ListingsSerializer

class BookingViewset(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
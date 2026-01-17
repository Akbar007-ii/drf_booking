
from .models import Hotel,Room
from django_filters.rest_framework import FilterSet



class RoomFilter(FilterSet):
    class Meta:
        model = Room
        fields = {
            'room_type': ['exact'],
            'room_status': ['exact'],
            'hotel__price': ['gt','lt']
        }

class HotelFilter(FilterSet):
    class Meta:
        model = Hotel
        fields = {
            'country': ['exact'],
            'city': ['exact'],
            'service': ['exact']
        }

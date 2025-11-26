from django_filters import FilterSet
from .models import Room , Hotel


class RoomFilter(FilterSet):
    class Meta:
        model = Room
        fields = {
            'room_type': ['exact'],
            'room_status': ['exact'],
            'room_number': ['exact'],
            'price': ['gt', 'lt'],

        }


class HotelFilter(FilterSet):
    class Meta:
        model = Hotel
        fields = {
            'hotel_name': ['exact'],
            'country': ['exact'],
            'city': ['exact'],
            'hotel_services': ['exact'],
            'hotel_stars': ['gt', 'lt'],

        }
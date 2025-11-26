from django.urls import path, include
from .views import (UserProfileListAPIView,UserProfileDetailAPIView,CityListAPIView,CityDetailAPIView,HotelListAPIView,HotelDetailAPIView,
                    ReviewCreateAPIView, BookingViewSet, RoomListAPIView,RoomDetailAPIView,RegisterView,CustomLoginView,LogoutView, ReviewEditAPIView , HotelViewSet,RoomViewSet)
from rest_framework import routers
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView,
)

router = routers.SimpleRouter()
router.register(r'booking', BookingViewSet),
router.register(r'hotel_create', HotelViewSet)
router.register(r'room_create', RoomViewSet)

urlpatterns = [
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/token/verify/', TokenVerifyView.as_view(), name='token_verify'),
    path('register/', RegisterView.as_view(), name='register_list'),
    path('login/', CustomLoginView.as_view(), name='login_list'),
    path('logout/', LogoutView.as_view(), name='logout_list'),
    path('', include(router.urls)),
    path('city/', CityListAPIView.as_view(), name='city_list'),
    path('city/<int:pk>/', CityDetailAPIView.as_view(), name='city_detail'),
    path('hotel/', HotelListAPIView.as_view(), name='hotel_list'),
    path('hotel/<int:pk>/', HotelDetailAPIView.as_view(), name='hotel_detail'),
    path('room/', RoomListAPIView.as_view(), name='room_list'),
    path('room/<int:pk>/', RoomDetailAPIView.as_view(), name='room_detail'),
    path('user/', UserProfileListAPIView.as_view(), name='user_list'),
    path('user/<int:pk>/', UserProfileDetailAPIView.as_view(), name='user_detail'),
    path('review/', ReviewCreateAPIView.as_view(), name='review'),
    path('review/<int:pk>/', ReviewEditAPIView.as_view(), name='review_edit')
]
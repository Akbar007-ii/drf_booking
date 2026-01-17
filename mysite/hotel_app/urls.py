from django.urls import path,include
from rest_framework import routers
from .views import (UserPofileViewSet,CountryListViewSet,CountryDetailViewSet,CityListViewSet,CityDetailViewSet,
                    HotelViewSet,ServiceViewSet,ImageHotelViewSet,ImageRoomViewSet,
                    RoomViewSet,ReviewViewSet,BookingViewSet,CustomLoginView,LogoutView,RegisterView)

router = routers.DefaultRouter()

router.register(r'user_profile',UserPofileViewSet,basename='user-profile')
router.register(r'hotel',HotelViewSet,basename='hotel')
router.register(r'service',ServiceViewSet,basename='service')
router.register(r'image_hotel',ImageHotelViewSet,basename='image-hotel')
router.register(r'image_room',ImageRoomViewSet,basename='image-room')
router.register(r'room',RoomViewSet,basename='room')
router.register(r'review',ReviewViewSet,basename='review')
router.register(r'booking',BookingViewSet,basename='booking')

urlpatterns = [

    path( '',include(router.urls)),
    path('register/', RegisterView.as_view(),name='register'),
    path('login/',CustomLoginView.as_view(),name='login'),
    path('logout/',LogoutView.as_view(),name='logout'),
    path('city/',CityListViewSet.as_view(),name='city_list'),
    path('city/<int:pk>/',CityDetailViewSet.as_view(), name='city_detail'),
    path('country/', CountryListViewSet.as_view(), name='country_list'),
    path('country/<int:pk>/', CountryDetailViewSet.as_view(), name='country_detail'),
]
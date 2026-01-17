from rest_framework import viewsets,generics,permissions,status
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from .models import (UserProfile,Country,City,Hotel,Service,ImageHotel,
                     ImageRoom,Room,Review,Booking)
from .serializers import (UserProfileSerializers,CountryDetailSerializers,CountryListSerializers,CityListSerializers,CityDetailSerializers,
                          HotelSerializers,ServiceSerializers,ImageHotelSerializers,
                          ImageRoomSerializers,RoomSerializers,
                          ReviewSerializers,BookingSerializers,UserSerializer,LoginSerializer)
from rest_framework.filters import SearchFilter,OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .filters import RoomFilter,HotelFilter
from .pagination import HotelPagination,RoomPagination
from .permission import CheckHotelStatus,CheckOwner
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken

class RegisterView(generics.CreateAPIView):
    serializer_class = UserSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class CustomLoginView(TokenObtainPairView):
    serializer_class = LoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
        except Exception:
            return Response({"detail": "Неверные учетные данные"}, status=status.HTTP_401_UNAUTHORIZED)

        user = serializer.validated_data
        return Response(serializer.data, status=status.HTTP_200_OK)


class LogoutView(generics.GenericAPIView):
    def post(self, request, *args, **kwargs):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response(status=status.HTTP_205_RESET_CONTENT)
        except Exception:
            return Response(status=status.HTTP_400_BAD_REQUEST)

class UserPofileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializers

class CountryListViewSet(generics.ListCreateAPIView):
    queryset = Country.objects.all()
    serializer_class = CountryListSerializers

class CountryDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Country.objects.all()
    serializer_class = CountryDetailSerializers

class CityListViewSet(generics.ListCreateAPIView):
    queryset = City.objects.all()
    serializer_class = CityListSerializers

class CityDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = City.objects.all()
    serializer_class = CityDetailSerializers

class HotelViewSet(viewsets.ModelViewSet):
    queryset = Hotel.objects.all()
    serializer_class = HotelSerializers
    pagination_class = HotelPagination
    permission_classes =  [IsAuthenticatedOrReadOnly,CheckHotelStatus,CheckOwner]

    filter_backends = [SearchFilter, DjangoFilterBackend]
    search_fields = ['hotel_name']
    filterset_class = HotelFilter

class ServiceViewSet(viewsets.ModelViewSet):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializers

class ImageHotelViewSet(viewsets.ModelViewSet):
    queryset = ImageHotel.objects.all()
    serializer_class = ImageHotelSerializers

class ImageRoomViewSet(viewsets.ModelViewSet):
    queryset = ImageRoom.objects.all()
    serializer_class = ImageRoomSerializers

class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.all()
    serializer_class = RoomSerializers
    pagination_class = RoomPagination

    filter_backends = [SearchFilter,OrderingFilter,DjangoFilterBackend]
    search_fields = ['room_name']
    ordering_fields = ['hotel__price']
    filterset_class = RoomFilter

class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializers

class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializers



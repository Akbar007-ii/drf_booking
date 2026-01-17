from .models import (UserProfile,Country,City,Hotel,Service,ImageHotel,
                     ImageRoom,Room,Review,Booking)
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'email', 'password', 'first_name', 'last_name', 'age',
                  'phone_number',]
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class UserProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class CountryListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['id','country_name']


class ServiceSerializers(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['id', 'service_name']

class CityListSerializers(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id','city_name']

class ReviewSerializers(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'

class HotelSimpleSerializers(serializers.ModelSerializer):
    country = CountryListSerializers()
    city = CityListSerializers()
    service = ServiceSerializers(many=True)
    avg_rating = serializers.SerializerMethodField()
    class Meta:
        model = Hotel
        fields = ['id','hotel_name','country','city','service','avg_rating']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

class CountryDetailSerializers(serializers.ModelSerializer):
    country_hotel = HotelSimpleSerializers(read_only=True,many=True)
    class Meta:
        model = Country
        fields = '__all__'



class CityDetailSerializers(serializers.ModelSerializer):
    hotel_city = HotelSimpleSerializers(read_only=True,many=True)
    class Meta:
        model = City
        fields = '__all__'



class HotelSerializers(serializers.ModelSerializer):
    country = CountryListSerializers()
    city = CityListSerializers()
    service = ServiceSerializers(many=True)
    avg_rating = serializers.SerializerMethodField()
    count_rating = serializers.SerializerMethodField()

    class Meta:
        model = Hotel
        fields = ['id','hotel_name','country','city','service','avg_rating','count_rating','owner']

    def get_avg_rating(self,obj):
        return obj.get_avg_rating()

    def get_count_rating(self,obj):
        return obj.get_count_rating()




class ImageHotelSerializers(serializers.ModelSerializer):
    class Meta:
        model = ImageHotel
        fields = '__all__'

class ImageRoomSerializers(serializers.ModelSerializer):
    class Meta:
        model = ImageRoom
        fields = '__all__'

class RoomSerializers(serializers.ModelSerializer):
    hotel = HotelSerializers()
    class Meta:
        model = Room
        fields = ['id','room_name','room_image','room_type','room_status','hotel']



class BookingSerializers(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'
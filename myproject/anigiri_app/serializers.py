from django.contrib.auth import authenticate
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken

from.admin import (UserProfile, City, Property, PropertyImage,
                     Booking, Review, Amenity)

class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name','username','email', 'password', ]
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class UserLoginSerializer(serializers.Serializer):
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


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'



class UserProfilePropertySerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('id', 'username','avatar')

class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ('city_name', 'city_image')

class PropertyImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyImage
        fields = ('image',)

class AmenitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Amenity
        fields = ('name',)

class PropertyListSerializer(serializers.ModelSerializer):
    property = PropertyImageSerializer(many=True, read_only=True)
    owner = UserProfilePropertySerializer()
    amenitie = AmenitySerializer(many=True, read_only=True)
    class Meta:
        model = Property
        fields = ('id','title', 'description','price_per_night', 'property_type',
                  'rules','max_guests','owner','amenitie','property','get_avg_rating', 'get_count_people')

    def get_avg_rating(self, obj):
        return obj.get_avg_rating

    def get_count_people(self, obj):
        return obj.get_count_people()


class PropertyCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Property
        fields = '__all__'

class BookingListSerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(format('%Y-%m-%d'), read_only=True)
    check_in = serializers.DateTimeField(format('%Y-%m-%d'), read_only=True)
    check_out = serializers.DateTimeField(format('%Y-%m-%d'), read_only=True)
    class Meta:
        model = Booking
        fields = ('id','property', 'guest', 'check_in', 'check_out',  'status', 'created_at')

class BookingCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'


class BookingDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ('id','status','check_in', 'check_out')

class ReviewCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'


class ReviewSerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(format='%Y/%m/%d')
    class Meta:
        model = Review
        fields = ('id','rating', 'comment', 'created_at')

class PropertyDetailSerializer(serializers.ModelSerializer):
    property = PropertyImageSerializer(many=True, read_only=True)
    owner = UserProfilePropertySerializer()
    prop_reviews = ReviewSerializer(many=True, read_only=True)
    amenitie = AmenitySerializer(many=True, read_only=True)


    class Meta:
        model = Property
        fields = ('title', 'description','price_per_night', 'property_type',
                  'rules','max_guests','owner','amenitie','bedrooms','property', 'bathrooms','get_avg_rating', 'get_count_people', 'prop_reviews')

    def get_avg_rating(self, obj):
        return obj.get_avg_rating

    def get_count_people(self, obj):
        return obj.get_count_people()


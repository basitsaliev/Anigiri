from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MaxValueValidator, MinValueValidator
from phonenumber_field.modelfields import PhoneNumberField

class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(18), MaxValueValidator(18)],
                                           null=True, blank=True)
    phone_number = PhoneNumberField(null=True, blank=True)
    RoleChoices = (
    ('guest', 'guest'),
    ('host', 'host'),
    ('admin', 'admin'),
    )
    user_role = models.CharField(max_length=20, choices=RoleChoices,default='guest')
    registered_data = models.DateTimeField(auto_now_add=True)
    avatar = models.ImageField(upload_to='user_photo', null=True, blank=True)


class City(models.Model):
    city_image = models.ImageField(upload_to='city_images')
    city_name = models.CharField(max_length=100)


class Property(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    price_per_night = models.PositiveSmallIntegerField()
    PropertyTypeChoices = (
    ('apartment', 'apartment'),
    ('house', 'house'),
    ('studio ', 'studio ')
    )
    property_type = models.CharField(max_length=20, choices=PropertyTypeChoices)
    RulesChoices = (
    ('no_smoking', 'no_smoking'),
    ('pets_allowed', 'pets_allowed'),
    )
    rules = models.CharField(max_length=20, choices=RulesChoices)
    max_guests = models.PositiveSmallIntegerField()
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE , related_name='properties')
    bedrooms = models.PositiveSmallIntegerField()
    bathrooms = models.PositiveSmallIntegerField()


    def get_avg_rating(self):
        reviews = self.prop_reviews.all()
        if reviews.exists():
            return round(sum([i.rating for i in reviews]) / reviews.count(), 1)
        return 0

    def get_count_people(self):
        return self.prop_reviews.count()




class PropertyImage(models.Model):
   property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='property')
   image = models.ImageField()

   def __str__(self):
       return f'{self.property}, {self.image}'

class Booking(models.Model):
    property = models.PositiveSmallIntegerField()
    guest = models.PositiveSmallIntegerField()
    check_in = models.DateTimeField()
    check_out = models.DateTimeField()
    StatusChoices = (
    ('pending', 'pending'),
    ('approved', 'approved'),
    ('rejected', 'rejected'),
    ('cancelled', 'cancelled'),
    )
    status = models.CharField(max_length=20, choices=StatusChoices)
    created_at = models.DateTimeField(auto_now_add=True)


class Review(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='prop_reviews')
    guest = models.PositiveSmallIntegerField()
    rating = models.PositiveSmallIntegerField(choices = [(i, str(i))for i in range(1, 6)])
    comment = models.TextField()
    created_at = models.DateTimeField()


class Amenity(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='amenitie', null=True, blank=True)
    AmenityChoices = (
    ('wifi', 'wifi'),
    ('air conditioner', 'air conditioner'),
    )
    name = models.CharField(max_length=20, choices=AmenityChoices)







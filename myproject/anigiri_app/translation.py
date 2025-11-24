from django.contrib import admin
from .models import (UserProfile, City, Property, PropertyImage,
                     Booking, Review, Amenity)
from modeltranslation.translator import register, TranslationOptions


@register(UserProfile)
class ProductTranslationOptions(TranslationOptions):
    fields = ('user_role',)

@register(City)
class ProductTranslationOptions(TranslationOptions):
    fields = ('city_name',)

@register(Property)
class ProductTranslationOptions(TranslationOptions):
    fields = ('title', 'description', 'property_type', 'rules', )

@register(Booking)
class ProductTranslationOptions(TranslationOptions):
    fields = ('status', )

@register(Review)
class ProductTranslationOptions(TranslationOptions):
    fields = ('comment', )

@register(PropertyImage)
class ProductTranslationOptions(TranslationOptions):
    fields = ()

@register(Amenity)
class ProductTranslationOptions(TranslationOptions):
    fields = ('name',)

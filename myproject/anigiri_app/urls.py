from django.urls import path, include
from rest_framework import routers
from .views import (UserProfileViewSet, CityViewSet, PropertyListAPIView, PropertyDetailAPIView,
                    PropertyImageViewSet,PropertyViewSet,BookingListAPIView,BookingViewSet,BookingDetailAPIView,
                    ReviewCreateAPIView, ReviewEditAPIView,AmenityViewSet, RegisterView, LoginView, LogoutView)

routers = routers.SimpleRouter()
routers.register('userprofile', UserProfileViewSet)
routers.register('city', CityViewSet)
routers.register('color', PropertyViewSet)
routers.register('dolor', BookingViewSet)
routers.register('propertyimage', PropertyImageViewSet)
routers.register('amenities', AmenityViewSet)

urlpatterns = [
    path('', include(routers.urls)),
    path('property/', PropertyListAPIView.as_view()),
    path('property/<int:pk>/', PropertyDetailAPIView.as_view()),
    path('booking/', BookingListAPIView.as_view()),
    path('booking/<int:pk>/', BookingDetailAPIView.as_view()),
    path('review/', ReviewCreateAPIView.as_view()),
    path('review/<int:pk>/', ReviewEditAPIView.as_view()),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]
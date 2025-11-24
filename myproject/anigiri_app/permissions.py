from rest_framework import viewsets
from rest_framework.permissions import BasePermission

class CheckReviewPermission(BasePermission):
    def has_permission(self, request, view):
        return request.user.user_role == 'guest'

class CheckBookingPermission(BasePermission):
    def has_permission(self, request, view):
        return request.user.user_role == 'guest'

class CreatePropertyPermission(BasePermission):
    def has_permission(self, request, view):
        return request.user.user_role == 'host'

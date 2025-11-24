from .models import Property
from django_filters import FilterSet

class PropertyFilter(FilterSet):
    class Meta:
        model = Property
        fields = {
            'property_type': ['exact'],
            'price_per_night': ['gt', 'lt'],
            'max_guests': ['exact'],
            'bedrooms': ['exact'],
        }

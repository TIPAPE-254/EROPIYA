from django.urls import path
from .views import CalculateFootprintView, ListFootprintsView, CarbonCreditsView

urlpatterns = [
    path('calculate/', CalculateFootprintView.as_view(), name='calculate_footprint'),
    path('footprints/', ListFootprintsView.as_view(), name='list_footprints'),
    path('credits/', CarbonCreditsView.as_view(), name='carbon_credits'),
]
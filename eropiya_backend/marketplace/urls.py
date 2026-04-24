from django.urls import path
from .views import ListCreditsView, BuyCreditsView

urlpatterns = [
    path('credits/', ListCreditsView.as_view(), name='list_credits'),
    path('buy/', BuyCreditsView.as_view(), name='buy_credits'),
]
from rest_framework import serializers
from .models import CreditListing

class CreditListingSerializer(serializers.ModelSerializer):
    seller_username = serializers.CharField(source='seller.username', read_only=True)

    class Meta:
        model = CreditListing
        fields = '__all__'

class BuyCreditsSerializer(serializers.Serializer):
    listing_id = serializers.IntegerField()
    amount = serializers.FloatField()
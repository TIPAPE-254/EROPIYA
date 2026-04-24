from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import serializers
from django.db import transaction
from .models import CreditListing
from .serializers import CreditListingSerializer, BuyCreditsSerializer
from carbon.models import CarbonCredit

class ListCreditsView(generics.ListCreateAPIView):
    permission_classes = (IsAuthenticated,)
    serializer_class = CreditListingSerializer

    def get_queryset(self):
        return CreditListing.objects.filter(sold=False)

    def perform_create(self, serializer):
        # Check if user has enough credits
        credit = CarbonCredit.objects.get(user=self.request.user)
        if credit.credits_available >= serializer.validated_data['credits_amount']:
            credit.credits_available -= serializer.validated_data['credits_amount']
            credit.save()
            serializer.save(seller=self.request.user)
        else:
            raise serializers.ValidationError("Not enough credits available")

class BuyCreditsView(generics.CreateAPIView):
    permission_classes = (IsAuthenticated,)
    serializer_class = BuyCreditsSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        listing_id = serializer.validated_data['listing_id']
        amount = serializer.validated_data['amount']

        with transaction.atomic():
            listing = CreditListing.objects.select_for_update().get(id=listing_id, sold=False)
            if listing.credits_amount >= amount:
                buyer_credit, _ = CarbonCredit.objects.get_or_create(user=request.user)
                seller_credit = CarbonCredit.objects.get(user=listing.seller)

                cost = amount * listing.price_per_credit
                if request.user.wallet_balance >= cost:
                    request.user.wallet_balance -= cost
                    listing.seller.wallet_balance += cost
                    request.user.save()
                    listing.seller.save()

                    buyer_credit.credits_available += amount
                    buyer_credit.save()

                    if listing.credits_amount == amount:
                        listing.sold = True
                    else:
                        listing.credits_amount -= amount
                    listing.save()

                    return Response({'message': 'Purchase successful'}, status=status.HTTP_200_OK)
                else:
                    return Response({'error': 'Insufficient funds'}, status=status.HTTP_400_BAD_REQUEST)
            else:
                return Response({'error': 'Not enough credits in listing'}, status=status.HTTP_400_BAD_REQUEST)

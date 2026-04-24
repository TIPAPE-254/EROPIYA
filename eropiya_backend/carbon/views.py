from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import CarbonFootprint, CarbonCredit
from .serializers import CarbonFootprintSerializer, CarbonCreditSerializer, CalculateFootprintSerializer

class CalculateFootprintView(generics.CreateAPIView):
    permission_classes = (IsAuthenticated,)
    serializer_class = CalculateFootprintSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        footprint = CarbonFootprint.objects.create(
            user=request.user,
            activity_type=serializer.validated_data['activity_type'],
            emission_value=serializer.validated_data['emission_value']
        )
        # Generate credits based on emission (simple logic: 1 credit per 10 units emission)
        credits_generated = serializer.validated_data['emission_value'] / 10
        credit, created = CarbonCredit.objects.get_or_create(user=request.user)
        credit.credits_generated += credits_generated
        credit.credits_available += credits_generated
        credit.save()
        return Response(CarbonFootprintSerializer(footprint).data, status=status.HTTP_201_CREATED)

class ListFootprintsView(generics.ListAPIView):
    permission_classes = (IsAuthenticated,)
    serializer_class = CarbonFootprintSerializer

    def get_queryset(self):
        return CarbonFootprint.objects.filter(user=self.request.user)

class CarbonCreditsView(generics.RetrieveAPIView):
    permission_classes = (IsAuthenticated,)
    serializer_class = CarbonCreditSerializer

    def get_object(self):
        credit, created = CarbonCredit.objects.get_or_create(user=self.request.user)
        return credit

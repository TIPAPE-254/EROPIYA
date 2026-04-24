from rest_framework import serializers
from .models import CarbonFootprint, CarbonCredit

class CarbonFootprintSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarbonFootprint
        fields = '__all__'

class CarbonCreditSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarbonCredit
        fields = '__all__'

class CalculateFootprintSerializer(serializers.Serializer):
    activity_type = serializers.CharField()
    emission_value = serializers.FloatField()
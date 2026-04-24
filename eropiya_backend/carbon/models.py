from django.db import models
from accounts.models import User

class CarbonFootprint(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    activity_type = models.CharField(max_length=100)
    emission_value = models.FloatField()
    date = models.DateField(auto_now_add=True)

class CarbonCredit(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    credits_generated = models.FloatField(default=0)
    credits_available = models.FloatField(default=0)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

from django.db import models
from accounts.models import User

class CreditListing(models.Model):
    seller = models.ForeignKey(User, on_delete=models.CASCADE)
    credits_amount = models.FloatField()
    price_per_credit = models.DecimalField(max_digits=10, decimal_places=2)
    total_price = models.DecimalField(max_digits=15, decimal_places=2)
    listed_date = models.DateTimeField(auto_now_add=True)
    sold = models.BooleanField(default=False)

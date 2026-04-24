from django.db import models

class Project(models.Model):
    TYPE_CHOICES = [
        ('solar', 'Solar'),
        ('wind', 'Wind'),
    ]
    title = models.CharField(max_length=200)
    type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    description = models.TextField()
    funding_goal = models.DecimalField(max_digits=15, decimal_places=2)
    current_funding = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    roi = models.FloatField()  # percentage

class Investment(models.Model):
    user = models.ForeignKey('accounts.User', on_delete=models.CASCADE)
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=15, decimal_places=2)
    returns = models.DecimalField(max_digits=15, decimal_places=2, default=0)

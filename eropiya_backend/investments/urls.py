from django.urls import path
from .views import ListProjectsView, InvestView, MyInvestmentsView

urlpatterns = [
    path('projects/', ListProjectsView.as_view(), name='list_projects'),
    path('invest/', InvestView.as_view(), name='invest'),
    path('my-investments/', MyInvestmentsView.as_view(), name='my_investments'),
]
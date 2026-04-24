from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db import transaction
from .models import Project, Investment
from .serializers import ProjectSerializer, InvestmentSerializer, InvestSerializer

class ListProjectsView(generics.ListAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer

class InvestView(generics.CreateAPIView):
    permission_classes = (IsAuthenticated,)
    serializer_class = InvestSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        project_id = serializer.validated_data['project_id']
        amount = serializer.validated_data['amount']

        with transaction.atomic():
            project = Project.objects.select_for_update().get(id=project_id)
            if request.user.wallet_balance >= amount:
                request.user.wallet_balance -= amount
                request.user.save()

                project.current_funding += amount
                project.save()

                investment = Investment.objects.create(
                    user=request.user,
                    project=project,
                    amount=amount
                )

                # Calculate returns (simple: amount * roi / 100)
                returns = amount * (project.roi / 100)
                investment.returns = returns
                investment.save()

                return Response(InvestmentSerializer(investment).data, status=status.HTTP_201_CREATED)
            else:
                return Response({'error': 'Insufficient funds'}, status=status.HTTP_400_BAD_REQUEST)

class MyInvestmentsView(generics.ListAPIView):
    permission_classes = (IsAuthenticated,)
    serializer_class = InvestmentSerializer

    def get_queryset(self):
        return Investment.objects.filter(user=self.request.user)

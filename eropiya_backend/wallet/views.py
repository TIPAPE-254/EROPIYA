from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Transaction
from .serializers import TransactionSerializer, DepositSerializer

class TransactionsView(generics.ListCreateAPIView):
    permission_classes = (IsAuthenticated,)
    serializer_class = TransactionSerializer

    def get_queryset(self):
        return Transaction.objects.filter(user=self.request.user)

    def create(self, request, *args, **kwargs):
        # For simplicity, assume deposit
        serializer = DepositSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        amount = serializer.validated_data['amount']
        request.user.wallet_balance += amount
        request.user.save()
        transaction = Transaction.objects.create(
            user=request.user,
            type='deposit',
            amount=amount,
            status='completed'
        )
        return Response(TransactionSerializer(transaction).data, status=status.HTTP_201_CREATED)

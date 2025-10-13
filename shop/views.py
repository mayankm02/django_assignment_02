from rest_framework import generics, permissions, status
from .models import Product, Order
from .serializers import ProductSerializer, OrderSerializer
from rest_framework.views import APIView
from rest_framework.response import Response

# Create Product - Admin only
class ProductCreateView(generics.CreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAdminUser]  # Only admin can create products

# Order Product - Customer only
class OrderCreateView(generics.CreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]  # Any logged-in user can order

    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)  # Automatically set customer to logged-in user

# products of a customer
class CustomerProductsView(generics.ListAPIView):
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAdminUser] 

    def get_queryset(self):
        # Get customer_id from URL
        customer_id = self.kwargs['customer_id']

        # Get all orders of that customer
        orders = Order.objects.filter(customer_id=customer_id)

        # Get all products from those orders
        products = Product.objects.filter(order__in=orders).distinct()
        return products

# delete product of a customer (only by admin)
class DeleteCustomerProductView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def delete(self, request, customer_id, product_id):
        order = Order.objects.filter(customer_id=customer_id, product_id=product_id).first()
        if order:
            order.delete()
            return Response(
                {"customer_id": customer_id, "message": "Product successfully deleted for customer."},
                status=status.HTTP_200_OK
            )
        return Response({"message": "No such product found for this customer"}, status=status.HTTP_404_NOT_FOUND)

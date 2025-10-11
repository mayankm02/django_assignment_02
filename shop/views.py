from rest_framework import generics, permissions
from .models import Product, Order
from .serializers import ProductSerializer, OrderSerializer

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
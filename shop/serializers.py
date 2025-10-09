from rest_framework import serializers
from .models import Product, Order

# Serializer for Product
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

# Serializer for Order
class OrderSerializer(serializers.ModelSerializer):
    customer = serializers.ReadOnlyField(source='customer.username')  # automatically set
    class Meta:
        model = Order
        fields = '__all__'

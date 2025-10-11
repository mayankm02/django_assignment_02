from django.urls import path
from .views import ProductCreateView, OrderCreateView, CustomerProductsView

urlpatterns = [
    path('product/create/', ProductCreateView.as_view(), name='create_product'),
    path('order/create/', OrderCreateView.as_view(), name='create_order'),
    path('customer/<int:customer_id>/products/', CustomerProductsView.as_view(), name='customer_products'),
]

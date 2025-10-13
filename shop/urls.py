from django.urls import path
from .views import ProductCreateView, OrderCreateView, CustomerProductsView, DeleteCustomerProductView

urlpatterns = [
    path('product/create/', ProductCreateView.as_view(), name='create_product'),
    path('order/create/', OrderCreateView.as_view(), name='create_order'),
    path('customer/<int:customer_id>/products/', CustomerProductsView.as_view(), name='customer_products'),
    path('customer/<int:customer_id>/product/<int:product_id>/', DeleteCustomerProductView.as_view(), name="delete_customer_product"),
]

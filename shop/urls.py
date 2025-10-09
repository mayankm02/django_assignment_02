from django.urls import path
from .views import ProductCreateView, OrderCreateView

urlpatterns = [
    path('product/create/', ProductCreateView.as_view(), name='create_product'),
    path('order/create/', OrderCreateView.as_view(), name='create_order'),
]

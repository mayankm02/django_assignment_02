from django.urls import path
from .views import CustomerSignupView, LoginView, CreateAdminView

urlpatterns = [
    path('signup/', CustomerSignupView.as_view(), name='customer_signup'),
    path('login/', LoginView.as_view(), name='login'),
    path('create-admin/', CreateAdminView.as_view(), name='create_admin'),
]

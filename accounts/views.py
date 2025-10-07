from django.shortcuts import render

# Create your views here.

from django.contrib.auth.models import User
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import CustomerSignupSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

#  Customer Sign-Up API
class CustomerSignupView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = [permissions.AllowAny]
    serializer_class = CustomerSignupSerializer

# Login API (JWT Token)
class LoginView(TokenObtainPairView):
    permission_classes = [permissions.AllowAny]

# Create Admin User via API (Optional)
class CreateAdminView(APIView):
    permission_classes = [permissions.IsAdminUser]  # Only admin can create another admin

    def post(self, request):
        username = request.data.get("username")
        email = request.data.get("email")
        password = request.data.get("password")

        if not username or not password:
            return Response({"error": "Username and password required"}, status=status.HTTP_400_BAD_REQUEST)

        user = User.objects.create_superuser(username=username, email=email, password=password)
        return Response({"message": "Admin user created successfully"})


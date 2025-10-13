from django.shortcuts import render

# Create your views here.

from django.contrib.auth.models import User
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import CustomerSignupSerializer, UserListSerializer, UserUpdateSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework.pagination import PageNumberPagination
# from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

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

class UserListView(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserListSerializer
    permission_classes = [permissions.IsAdminUser]


class UserPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'

class UserSearchView(generics.ListAPIView):
    serializer_class = UserListSerializer
    permission_classes = [permissions.IsAdminUser]
    pagination_class = UserPagination

    def get_queryset(self):
        queryset = User.objects.all()

        user_type = self.request.query_params.get('type')
        email = self.request.query_params.get('email')
        name = self.request.query_params.get('name')

        # Filter by user type (exact)
        if user_type == 'admin':
            queryset = queryset.filter(is_staff=True)
        elif user_type == 'normal':
            queryset = queryset.filter(is_staff=False)

        # Filter by exact email match
        if email:
            queryset = queryset.filter(email=email)

        # Filter by exact name match
        if name:
            queryset = queryset.filter(username=name)

        return queryset.order_by('id')

# view for update user details
class UserUpdateView(APIView):
    permission_classes = [permissions.IsAdminUser]  # Only admin can update

    def put(self, request):
        user_id = request.data.get('Id')

        # Try to get user
        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = UserUpdateSerializer(user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
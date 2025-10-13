from django.urls import path
from .views import CustomerSignupView, LoginView, CreateAdminView, UserListView, UserSearchView, UserUpdateView

urlpatterns = [
    path('signup/', CustomerSignupView.as_view(), name='customer_signup'),
    path('login/', LoginView.as_view(), name='login'),
    path('create-admin/', CreateAdminView.as_view(), name='create_admin'),
    path('user/list/', UserListView.as_view(), name='user_list'),
    path('user/search/', UserSearchView.as_view(), name='user_search'),
    path('user/', UserUpdateView.as_view(), name='update_user'),

]

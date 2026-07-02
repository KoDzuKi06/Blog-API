from django.urls import path
from . import views
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
 
urlpatterns = [
    path('users/', views.UserListAPIView.as_view(), name='user-list'),
    path('register/', views.UserCreateAPIView.as_view(), name='user-create'),
    #jwt
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
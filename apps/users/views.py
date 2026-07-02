from django.shortcuts import render
from .serialaizers import *
from rest_framework.generics import ListAPIView, CreateAPIView
from .models import User
# Create your views here.
class UserListAPIView(ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    
class UserCreateAPIView(CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserRegisterSerializer
    
from django.urls import path
from . import views

urlpatterns = [
    path('ListPost/', views.BlogListAPIView.as_view(), name='blog-list'),
    path('CreatePost/', views.BlogCreateAPIView.as_view(), name='blog-create'),
    path('DeletePost/<int:pk>/', views.BlogDeleteAPIView.as_view(), name='blog-delete'),
    path('UpdatePost/<int:pk>/', views.BlogUpdateAPIView.as_view(), name='blog-update'),
]
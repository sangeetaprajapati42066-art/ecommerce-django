from django.urls import path
from . import views

urlpatterns = [
    path('', views.list, name='list'),
    path('details/<int:pk>/', views.details, name='details'),
]
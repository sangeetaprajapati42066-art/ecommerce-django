from django.urls import path
from . import views

urlpatterns = [
     path('', views.admin_home, name='admin_home'),
    path('register-user/', views.register_user, name='admin_register_user'),
    path('register-vender/', views.register_vender, name='admin_register_vender'),
]
from django.urls import path
from auth_system import views

urlpatterns = [
    path('logout/', views.user_logout, name='logout'),
    path('login/', views.user_login, name='login'),
    path('register/', views.user_register, name="register")
]
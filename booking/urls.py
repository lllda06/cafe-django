from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('tables/', views.table_list, name='table_list'),
    path('reservations/new/', views.create_reservation, name='create_reservation'),
    path('reservations/my/', views.my_reservations, name='my_reservations'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='table_list'), name='logout'),
    path('register/', views.register, name='register'),
]
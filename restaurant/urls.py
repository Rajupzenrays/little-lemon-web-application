from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token

from . import views

urlpatterns = [
    path('menu-items/', views.MenuItemsView.as_view(), name='menu-items'),
    path('menu-items/<int:pk>/', views.MenuItemView.as_view(), name='menu-item'),
    path('bookings/', views.BookingsView.as_view(), name='bookings'),
    path('bookings/<int:pk>/', views.BookingView.as_view(), name='booking'),
    path('users/register/', views.RegisterUserView.as_view(), name='register'),
    path('users/login/', obtain_auth_token, name='login'),
]

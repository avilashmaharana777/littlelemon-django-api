from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),

    path('api/menu/', views.MenuList.as_view(), name='menu'),
    path('api/menu/<int:pk>/', views.MenuDetail.as_view(), name='menu-detail'),

    path('api/bookings/', views.BookingList.as_view(), name='bookings'),
    path('api/bookings/<int:pk>/', views.BookingDetail.as_view(), name='booking-detail'),
]
from django.urls import path
from . import views

urlpatterns = [
    path('', views.search, name='search'),
    path('user/<str:username>/', views.profile, name='profile'),
]

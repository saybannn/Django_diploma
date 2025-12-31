from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # main
    path('lecture/', views.lecture, name='lecture'),
    path('presentation/', views.presentation, name='presentation'),
    path('implementations/', views.implementations, name='implementations'),
]

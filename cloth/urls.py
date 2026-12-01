from django.urls import path
from .views import cloth_list

urlpatterns = [
    path('clothes/', cloth_list, name='cloth_list'),
]
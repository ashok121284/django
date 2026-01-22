from django.urls import path
from . import views

urlpatterns = [
    path('rahim/', views.rahim, name='rahim'),
]
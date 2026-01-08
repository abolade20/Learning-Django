from django.urls import path
from . import views

urlpatterns = [
    path('members/', views.shortcut, name='members'),
]
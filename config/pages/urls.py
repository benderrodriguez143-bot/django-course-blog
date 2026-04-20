from . import views
from django.urls import path
from django.contrib import admin


urlpatterns = [
    path('', views.hello, name='home'),
    path('shopping/', views.shopping, name='shopping'),
    path('friends/', views.friends, name='friends'),
    path('tasks/', views.tasks, name='tasks'),
    path('feedback/', views.feedback, name='feedback'),
    path('feedback/success/', views.feedback_success, name='feedback_success'),
    path('register/', views.register, name='register'),
]
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('send-sync/', views.handle_sms_sender_sync ),
    path('send-async/', views.handle_sms_sender_async ),
]

from django.shortcuts import render
from config.celery import *
from django.http import HttpResponse
# Create your views here.



def handle_sms_sender_sync(request):
    task=send_sms_to_user.apply_async()
    task.get() 
    return HttpResponse('<h1> sync view </h1>')


def handle_sms_sender_async(request):
    task=send_sms_to_user.apply_async()
    return HttpResponse('<h1> async view </h1>')



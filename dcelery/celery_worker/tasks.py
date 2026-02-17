from django.shortcuts import render
from celery import shared_task
# Create your views here.

@shared_task
def sharedTask():
    return 
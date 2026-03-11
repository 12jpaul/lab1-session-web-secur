from django.http import JsonResponse
from django.shortcuts import render
from core.models import Testing
from django.http import HttpResponse

def testing_view(request):
    # For now, return a simple static JSON response
    return JsonResponse({'message': 'Hello, world!'})
def health_check():
     return JsonResponse({'message': 'ok'})


def testing_view(request):
    return HttpResponse("Testing endpoint is working")

def health_view(request):
    return HttpResponse("Health check OK")
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404
from core.models import Testing
from core.serializers import TestingSerializer

def testing_view(request):
    testing_objects = Testing.objects.all()
    serializer = TestingSerializer(testing_objects, many=True)
    return JsonResponse(serializer.data, safe=False)

def testing_detail_view(request, id):
    testing_object = get_object_or_404(Testing, id=id)
    serializer = TestingSerializer(testing_object)
    return JsonResponse(serializer.data)
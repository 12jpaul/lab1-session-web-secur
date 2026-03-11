from django.http import JsonResponse
from django.shortcuts import render
from core.models import Testing
from .serializers import TestingSerializer

def health_check(request):
    """
    Returns a simple health check response.
    """
    return JsonResponse({'status': 'ok'})

def testing_view(request):
    """
    List all testing records from the database.
    """

    records = Testing.objects.all()
    serializer = TestingSerializer(records, many=True)
    return JsonResponse(serializer.data, safe=False)

def testing_detail_view(request, id):
    """
    Retrieve a single testing record by its id, handling 'Not Found' errors.
    """
    try:
        record = Testing.objects.get(pk=id)
        serializer = TestingSerializer(record)
        return JsonResponse(serializer.data)
    except Testing.DoesNotExist:
        return JsonResponse({'error': 'Record not found'}, status=404)
import os
import django
from django.test import Client
from rest_framework import status

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'EduFinApp.settings')
django.setup()

def test_auth():
    client = Client()
    # Test unauthorized access
    response = client.get('/api/transactions/')
    print(f"Status Code (Unauthorized): {response.status_code}")
    if response.status_code == 401:
        print("PASS: Unauthorized access blocked as expected.")
    else:
        print(f"FAIL: Expected 401, got {response.status_code}")
        print(f"Response Content: {response.content}")

if __name__ == "__main__":
    test_auth()

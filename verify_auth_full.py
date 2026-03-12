import os
import django
import base64
from django.test import Client
from rest_framework import status
from django.contrib.auth import get_user_model

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'EduFinApp.settings')
django.setup()

def test_auth():
    User = get_user_model()
    username = 'testuser'
    password = 'testpassword'
    
    # Ensure test user doesn't already exist
    User.objects.filter(username=username).delete()
    
    # Create test user
    user = User.objects.create_user(username=username, password=password)
    print(f"Created test user: {username}")
    
    client = Client()
    
    # 1. Test unauthorized access
    response = client.get('/api/transactions/')
    print(f"Status Code (Unauthorized): {response.status_code}")
    if response.status_code == 401:
        print("PASS: Unauthorized access blocked.")
    else:
        print(f"FAIL: Expected 401, got {response.status_code}")
    
    # 2. Test authorized access
    # Basic auth header: "Basic " + base64("username:password")
    auth_str = f"{username}:{password}"
    auth_header = "Basic " + base64.b64encode(auth_str.encode()).decode()
    
    # DRF checks HTTP_AUTHORIZATION
    response = client.get('/api/transactions/', HTTP_AUTHORIZATION=auth_header)
    print(f"Status Code (Authorized): {response.status_code}")
    if response.status_code == 200:
        print("PASS: Authorized access permitted.")
    else:
        print(f"FAIL: Expected 200, got {response.status_code}")
        print(f"Response data: {response.content}")

    # Clean up
    user.delete()
    print(f"Deleted test user: {username}")

if __name__ == "__main__":
    try:
        test_auth()
    except Exception as e:
        print(f"ERROR: {str(e)}")

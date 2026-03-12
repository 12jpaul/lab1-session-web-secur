import os
import django
import base64
from django.test import Client, override_settings
from rest_framework import status
from django.contrib.auth import get_user_model

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'EduFinApp.settings')
django.setup()

@override_settings(ALLOWED_HOSTS=['*'])
def test_auth():
    with open('test_output.txt', 'w', encoding='utf-8') as f:
        try:
            User = get_user_model()
            username = 'testuser_verify_final'
            password = 'testpassword_verify_final'
            
            User.objects.filter(username=username).delete()
            user = User.objects.create_user(username=username, password=password)
            f.write(f"Created test user: {username}\n")
            
            client = Client()
            
            # 1. Unauthorized
            response = client.get('/api/transactions/')
            f.write(f"Status Code (Unauthorized): {response.status_code}\n")
            if response.status_code == 401:
                f.write("PASS: Unauthorized access blocked.\n")
            else:
                f.write(f"FAIL: Expected 401, got {response.status_code}\n")
            
            # 2. Authorized
            auth_str = f"{username}:{password}"
            auth_header = "Basic " + base64.b64encode(auth_str.encode()).decode()
            response = client.get('/api/transactions/', HTTP_AUTHORIZATION=auth_header)
            f.write(f"Status Code (Authorized): {response.status_code}\n")
            if response.status_code == 200:
                f.write("PASS: Authorized access permitted.\n")
            else:
                f.write(f"FAIL: Expected 200, got {response.status_code}\n")
                f.write(f"Response data: {response.content.decode('utf-8')}\n")

            user.delete()
            f.write(f"Deleted test user: {username}\n")
            f.write("VERIFICATION_COMPLETE\n")
        except Exception as e:
            f.write(f"ERROR: {str(e)}\n")

if __name__ == "__main__":
    test_auth()

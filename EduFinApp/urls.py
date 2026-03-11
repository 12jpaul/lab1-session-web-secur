from django.contrib import admin
from django.urls import path, include
from core.views import testing_view, health_check, testing_detail_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('health', health_check, name='health-check'),
    path('testing', testing_view, name='testing-list'),
    path('testing/<int:id>', testing_detail_view, name='testing-detail'),
]
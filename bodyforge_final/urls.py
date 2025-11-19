from django.urls import path, include
from main_application import urls

urlpatterns = [
    path('',include('main_application.urls')),
]

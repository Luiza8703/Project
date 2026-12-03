from django.urls import path
from .views import home, api_data

urlpatterns = [
    path('', home),
    path('api/', api_data),
]
from django.urls import path
from .views import chef



urlpatterns = [
    path('team/', chef, name='chef')
]
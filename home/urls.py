from django.urls import path
from .views import index, add_about


urlpatterns = [
    path('', index, name= 'index'),
    path('about/', add_about,name='add_about' )
]
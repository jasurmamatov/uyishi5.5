from django.shortcuts import render

from cheaf.views import get_chef, get_pin_chef
from menu.views  import get_category, get_food
from .models import About,  Contact
# Create your views here.

def get_about():
    return About.objects.all().first()


def index(request):
    pin_chef = get_pin_chef()
    food = get_food()    
    about = get_about()
    categories = get_category()
    chef = get_chef()
    context = {
        'pin_chef':pin_chef,
        'food':food,
        'about':about,
        'categories':categories,
        'chef':chef,
        
        
    }
    return render(request, 'index.html', context)

def add_about(request):
    pin_chef = get_pin_chef()
    food = get_food()  
    about = get_about()
    chef = get_chef()  
    context = {
            'pin_chef':pin_chef,
            'food':food,
            'about':about,
            'chef':chef,
            
            
        }
    return render(request, 'about.html', context)
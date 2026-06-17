from django.shortcuts import render
from .models import Chef
from menu.views import get_food
# Create your views here.


def get_chef():
    return Chef.objects.all().order_by('-id')



def get_pin_chef():
    return Chef.objects.filter(pin = True).first()


def chef(request):
    chef = get_chef()
    pin_chef = get_pin_chef()
    food = get_food()
    context = {
        'chef':chef,
        'pin_chef':pin_chef ,
        'food': food
     }
    return render(request, 'team.html', context)
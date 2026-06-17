from django.shortcuts import render
from .models import Food, Category
# Create your views here.
def get_category():
    return Category.objects.all().order_by('-id')


def get_food():
    return Food.objects.all().order_by('-id')




def menu(request):
    food = get_food()
    categories= get_category()
    
    
    context = {
        'food':food,
        'categories':categories
    }
    return render(request, 'menu.html', context)
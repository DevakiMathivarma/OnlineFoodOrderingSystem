from django.shortcuts import render, get_object_or_404
from .models import Restaurant, MenuItem

def home(request):
    restaurants = Restaurant.objects.all()
    return render(request, 'restaurants/home.html', {'restaurants': restaurants})
from django.shortcuts import render, get_object_or_404
from .models import Restaurant

from django.shortcuts import render, get_object_or_404
from .models import Restaurant

def restaurant_detail(request, restaurant_id):  # must match <int:pk>
    restaurant = get_object_or_404(Restaurant, pk=restaurant_id)
    menu_items = restaurant.menu.all()  # use related_name='menu' in MenuItem
    return render(request, 'restaurants/detail.html', {'restaurant': restaurant, 'menu_items': menu_items})

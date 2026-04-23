from django.shortcuts import render
from restaurant.models import Restaurant

def home(request):
    restaurants = Restaurant.objects.all()
    return render(request, 'core/home.html', {'restaurants': restaurants})

from restaurant.models import Restaurant, Dish

def restaurant_detail(request, id):
    restaurant = Restaurant.objects.get(id=id)
    dishes = Dish.objects.filter(restaurant=restaurant)
    return render(request, 'core/restaurant_detail.html', {
        'restaurant': restaurant,
        'dishes': dishes
    })
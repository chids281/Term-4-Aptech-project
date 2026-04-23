from django.contrib import admin
from .models import Restaurant, Category, FoodType, Dish

admin.site.register(Restaurant)
admin.site.register(Category)
admin.site.register(FoodType)
admin.site.register(Dish)
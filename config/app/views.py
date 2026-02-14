from django.shortcuts import render
from django.http import HttpRequest

from .models import Category, Product

def index(request: HttpRequest):
    return render(request,"app/index.html")

def home(request: HttpRequest):

    
    categories = Category.objects.all()

    context = {
        'title': 'Korzinka Supermarket',
        'categories': categories
    }

    return render(request, "app/index.html",context)


def drink(request: HttpRequest):

    products = Product.objects.filter(category__name = "Drinks")

    context = {
        'products': products,
        'title': 'Drink Products'
    }

    return render(request,"app/drink.html",context)

def vegateble(request: HttpRequest):

    products = Product.objects.filter(category__name = "Vegatebles")

    context = {
        'products': products,
        'title': 'Vegateble Products'
    }
    
    return render(request,"app/vegateble.html",context)

def fruit(request: HttpRequest):

    products = Product.objects.filter(category__name = "Fruits")

    context = {
        'products': products,
        'title': 'Fruit Products'
    }

    return render(request,"app/fruit.html",context)

def bread(request: HttpRequest):

    products = Product.objects.filter(category__name = "Breads")
    
    context = {
        'products': products,
        'title': 'Bread Products'
    }

    return render(request,"app/bread.html",context)



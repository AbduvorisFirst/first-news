from django.shortcuts import render
from .models import Product, Popular, Category, Client

# Create your views here.
def index(request):
    product = Product.objects.all().order_by('-id')

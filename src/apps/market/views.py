from django.shortcuts import render
from django.http.request import HttpRequest
from .models import Product


def main_menu(requests:HttpRequest):
    products = Product.objects.all()
    res = render(requests,"pages/market/main.html",context={"products":products})
    return res
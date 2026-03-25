from django.shortcuts import render
from django.http import HttpRequest
from .user_rules.def_user import UserRules
# Create your views here.
from .render.auth_render import DefaultAuthRender as auth_render
from django.contrib.auth.decorators import login_required

def login(request):
    if request.method == "GET":
        # Рендер страницы
        return render(request,"pages/login.html")
    return auth_render().error_msg(request,"","Не правильный способ метода!")

def login_block(request):
    if request.method == "POST":
        print("is correct")
        return UserRules().authentication(request)
    return auth_render().error_msg(request,"","Не правильный способ метода!")


def register(request):
    if request.method == "GET":
        # Рендер страницы
        return render(request,"pages/register.html")
    return auth_render().error_msg(request,"","Не правильный способ метода!")


def register_block(request):
    if request.method == "POST":
        # Регистрация
        return UserRules().register(request)
    return auth_render().error_msg(request,"","Не правильный способ метода!")

@login_required
def logout(request:HttpRequest):
    return UserRules().logout(request)
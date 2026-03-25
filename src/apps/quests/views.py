from django.shortcuts import render
from django.contrib.auth import get_user_model
from .service.quantity import QuantityService
from django.contrib.auth.decorators import login_required
# Create your views here.
User = get_user_model()

class UserObject():
    def __init__(self,user):
        self.username = user.username
        self.is_authenticated = user.is_authenticated
        pass


def main(request):
    context = {}
    if request.user:
        user = UserObject(request.user)
        context['user'] = user
    print(context["user"].username)
    return render(request,"pages/main.html",context)

def message(request):
    print("Сюда доходит")
    return render(request,"blocks/_message.html",{"message":"Это мой тебе сообщение!"})

@login_required
def quantities(request):
    quantities = QuantityService.get()
    
    return render(
        request=request,
        template_name="pages/for_staff/quantities.html",
        context={
            "quantities":quantities,
            "is_staff":request.user.is_staff
        }
    )

@login_required
def set_quantity(request):
    if request.method == "POST" and request.user.is_staff:
        return QuantityService.set_quantity(request)
    quantities = QuantityService.get()
    
    return render(
        request=request,
        template_name="pages/for_staff/quantities.html",
        context={
            "quantities":quantities,
            "is_staff":request.user.is_staff
        }
    )

@login_required
def delete_quantity(request,id:int):
    if request.method == "GET" and request.user.is_staff:
        return QuantityService.delete_quantity(request,id)
    quantities = QuantityService.get()
    
    return render(
        request=request,
        template_name="pages/for_staff/quantities.html",
        context={
            "quantities":quantities,
            "is_staff":request.user.is_staff
        }
    )
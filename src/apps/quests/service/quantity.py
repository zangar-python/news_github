from ..models import Quantity
from django.shortcuts import render

class QuantityService():
    @staticmethod
    def set_quantity(request,data=None):
        if not data:
            data = request.POST
        title = data.get("title")
        text = data.get("text")
        
        if not title or not text:
            return render(
                request=request,
                # Надо сделать рендер
                template_name="blocks/_enter_quantity.html",
                context={
                    "message":"Пополните все поля!",
                    "is_staff":request.user.is_staff
                },
                
            )
        Quantity.objects.create(
            title=title,text=text
        )
        objects = Quantity.objects.all().order_by("-created_at")[:10]
        return render(
            request,
            "blocks/_enter_quantity.html",
            context={
                "quantities":objects,
                "is_staff":request.user.is_staff
            }
        )
    
    
    
    @staticmethod
    def get():
        return Quantity.objects.all().order_by("-created_at")[:10]
    @staticmethod
    def delete_quantity(request,_id):
        is_exists = Quantity.objects.filter(id=_id).exists()
        if not is_exists:
            return render(
                request=request,
                template_name="blocks/_enter_quantity.html",
                context={
                    "message":"Такого элемента не существует!",
                    "is_staff":request.user.is_staff
                }
            )
        quantity = Quantity.objects.get(id=_id)
        quantity.delete()
        all_ = Quantity.objects.all().order_by("-created_at")[:10]
        return render(
            request,
            "blocks/_enter_quantity.html",
            {
                "quantities":all_,
                "is_staff":request.user.is_staff
            }
        )
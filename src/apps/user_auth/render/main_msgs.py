from django.shortcuts import render

class MainMessage():
    @staticmethod
    def logout_acces(request):
        context = {
            "message":"Вы вышли из системы!"
        }
        return render(request,"pages/main.html",context)
    
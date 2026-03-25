from django.shortcuts import render,redirect


class DefaultAuthRender():
    @staticmethod
    def acces():
        return redirect("/")
    def error_msg(self,request,template_name,msg):
        context = {
            "message":msg
        }
        return render(request,template_name,context)
    
    @staticmethod
    def not_acces_error_username(request,username):
        context = {
            "message":f"Пользователь с таким именем уже существует! {username}"
        }
        return render(request,"blocks/_message.html",context)
    @staticmethod
    def not_acces_password_data(request):
        context = {
            "message":"Пароль должен быть не меньше 8 символов"
        }
        return render(request,"blocks/_message.html",context)
    @staticmethod
    def no_data(request):
        context = {
            "message":"Пополните поля имя пользователя и пароль"
        }
        return render(request,"blocks/_message.html",context)
    
    @staticmethod
    def not_acces(request):
        context = {
            "message":"Неправильный имя пользователя или пароль"
        }
        return render(request,"blocks/_message.html",context)

    
    @staticmethod
    def authenticated(request):
        context = {
            "message":"Вы уже авторизовались"
        }
        return render(request,"blocks/_message.html",context)
from ..models import CustomUser
from ..render.auth_render import DefaultAuthRender as render
from ..render.main_msgs import MainMessage as main_message
from django.http.request import HttpRequest
from django.contrib.auth import authenticate,login,logout

class UserRules():
    def __init__(self):
        pass
    
    def authentication(self,request:HttpRequest,data=None):
        if self.authenticated(request):
            return render.authenticated(request)
        if not data:
            data = request.POST
        username = data.get("username")
        password = data.get("password")
        if not password or not username:
            return render.no_data(request)
        user = authenticate(request,username=username,password=password)
        if not user:
            return render.not_acces(request)
        login(request,user)
        return render.acces()
    
    def register(self,request:HttpRequest,data=None):
        if not data:
            data = request.POST
        username = data.get("username")
        password = data.get("password")
        if not password or not username:
            return render.no_data(request)
        if len(password) < 8:
            return render.not_acces_password_data(request)
        
        if self.exist(username=username):
            return render.not_acces_error_username(request,username)
        
        user = CustomUser.objects.create_user(username=username,password=password)
        login(request,user)
        return render.acces()        
    
    def logout(self,request):
        logout(request)
        return main_message.logout_acces(request) 
        
    def authenticated(self,request:HttpRequest):
        return request.user.is_authenticated
    
    
    def exist(self,**kwargs):
        return CustomUser.objects.filter(**kwargs).exists()
    
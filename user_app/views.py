from django.shortcuts import render,redirect

# Create your views here.

from django.views.generic import View

from user_app.forms import UserRegisterForm

from user_app.models import User

from expense_app.models import Expense

from django.contrib.auth import authenticate,login,logout


#view:registration view

#methods required:get,post

class RegisterView(View):

    def get(self,request):

        form=UserRegisterForm()

        return render(request,"signup.html",{'form':form})
    
    def post(self,request):

        username=request.POST.get('username')

        first_name=request.POST.get('first_name')

        last_name=request.POST.get('last_name')

        password=request.POST.get('password')

        email=request.POST.get('email')

        User.objects.create_user(username=username,
                                 first_name=first_name,
                                 last_name=last_name,
                                 password=password,
                                 email=email)
        
        form=UserRegisterForm()

        return redirect("login")
    

class LoginView(View):

    def get(self,request):

        return render(request,'signin.html')
    
    def post(self,request):

        username=request.POST.get('username')

        password=request.POST.get('password')

        # Authenticating user data authenticate()

        user = authenticate(request,username=username,password=password)

        if user:

            login(request,user)

            return redirect("home")
        
        return render(request,"signin.html")
    

class LogoutView(View):

    def get(self,request):

        logout(request)

        return redirect("home")
    
    
class BaseView(View):

    def get(self,request):

        if request.user.is_authenticated:

           expenses=Expense.objects.filter(user=request.user)
        
           total_expense=sum(i.amount for i in expenses)

           return render(request,"home.html",{"expenses":expenses,"total_expense":total_expense})
    
        return render(request,"home.html")
 
           








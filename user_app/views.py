from django.shortcuts import render,redirect

from django.views.generic import View

from user_app.forms import UserregistrationForm

from user_app.models import User

from django.contrib.auth import authenticate , login,logout

from expense_app.models import Expense

# Create your views here.

# view :Registration view
# methods requried :get ,post

class RegisterView(View):

    def get(self,request):

        form = UserregistrationForm()

        return render(request,"signup.html",{"form":form})
    
    def post(self,request):

        print(request.POST)

        username = request.POST.get('username')

        first_name = request.POST.get('first_name')

        last_name = request.POST.get('last_name')

        password = request.POST.get('password')

        email = request.POST.get('email')

        User.objects.create_user(username = username,
                                 first_name = first_name,
                                 last_name = last_name,
                                 password = password,
                                 email = email)
        
        form = UserregistrationForm
        
        return redirect("login")
    
class LoginView(View):

    def get(self,request):

        return render(request,"login.html")
    
    def post(self,request):

        username = request.POST.get('username')

        password = request.POST.get('password')

        #  authenticating user data authenticate()

        user = authenticate(request,username= username , password = password)

        if user:

            login(request,user) 

            return redirect("home")
        
        return render(request,"login.html")
    
class LogoutView(View):

    def get(self,request):

        logout(request)

        return redirect("login")
    
class BaseView(View):

    def get(self,request):

        expenses = Expense.objects.filter(user = request.user)

        total_expense = 0

        for i in expenses:

            total_expense += i.amount

        return render(request,"home.html",{"expenses":expenses,"total_expense":total_expense})
    



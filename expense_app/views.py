from django.shortcuts import render ,redirect

from django.views.generic import View,UpdateView

from expense_app.forms import ExpenseForm

from expense_app.models import Expense

from django.shortcuts import get_object_or_404

from django.urls import reverse_lazy

from django.db.models import Q

# Create your views here.

class Add_Expense_view(View):

    def get(self,request):

        form = ExpenseForm()

        return render(request,"expense_add.html",{"form":form})
    
    def post(self,request):

        print(request.POST)

        form = ExpenseForm(request.POST)

        if form.is_valid():

            print(form.cleaned_data)

            expense = form.save(commit=False) # lets u attach the login user before saving

            expense.user = request.user #link expense to the logged in user

            expense.save() #use only when modelform

        return render(request,"expense_add.html",{"form":form})
    
class ExpenselistView(View):

    def get(self,request):

        expense = Expense.objects.filter(user = request.user)

        return render (request,"expense_list.html",{"expense":expense})
    
# class ExpenseupdateView(View):

#     def get(self,request,**kwargs):

#         id = kwargs.get('pk')

#         expense = Expense.objects.get(user = request.user,id = id)

#         form = ExpenseForm(instance=expense)

#         return render(request,"expense_update.html",{"form":form})

class Expense_updateView(UpdateView):

    model = Expense

    form_class = ExpenseForm

    template_name = "expense_update.html"

    success_url = reverse_lazy("home")

    def get_queryset(self):

        return Expense.objects.filter(user = self.request.user)
    
class ExpenseDeleteView(View):

    def get(self,request,**kwargs):

        id = kwargs.get('pk')

        expense = get_object_or_404(Expense,id = id ,user = request.user)

        expense.delete()

        return redirect("home")
    
class ExpenseSerach(View):

    template_name = "expense_serach.html"

    def get(self,request):

        query = request.GET.get('q')

        # filtering all epenses of the logged user

        expenses = Expense.objects.filter(user = request.user)

        # filtering using the query from thr filterd expenses above

        if query:

            expenses = expenses.filter(Q(title__icontains = query) | Q(category__icontains = query))

        return render(request,self.template_name,{"expenses":expenses})



    



    

    

from django.shortcuts import render,redirect

# Create your views here.

from django.views.generic import View,UpdateView

from expense_app.forms import ExpenseForm

from expense_app.models import Expense

from django.shortcuts import get_object_or_404

from django.urls import reverse_lazy

from django.db.models import Q

class Add_Expense_View(View):

    def get(self,request):

        form=ExpenseForm

        return render(request,"add_expense.html",{"form":form})
    
    def post(self,request):

        print(request.POST)

        form=ExpenseForm(request.POST)

        if form.is_valid():

            print(form.cleaned_data)

            expense=form.save(commit=False) # lets u attach the login user before saving

            expense.user=request.user # link expense to the logged in user

            expense.save()

        return redirect('home')
    


class ExpenseListView(View):

    def get(self,request):

        expenses=Expense.objects.filter(user=request.user)

        return render(request,"expense_list.html",{"expenses":expenses})
    

#class ExpenseUpdateView(View):

#   def get(self,request,**kwargs):

#     id=kwargs.get("pk")

#      expense=Expense.objects.get(user=request.user,id=id)

#     form=ExpenseForm(instance=expense)

#    return render(request,"expense_update.html",{"form":form})

class ExpenseUpdateView(UpdateView):

    model=Expense

    form_class=ExpenseForm

    template_name="expense_update.html"

    success_url=reverse_lazy("home")

    def get_queryset(self):

        return Expense.objects.filter(user=self.request.user)
    

class ExpenseDeleteView(View):

    def get(self,request,**kwargs):

        id=kwargs.get("pk")

        expense=get_object_or_404(Expense,id=id,user=request.user)

        expense.delete()

        return redirect("home")
    

class ExpenseSearchView(View):

    template_name="expense_search.html"

    def get(self,request):

        query=request.GET.get("q")

       #filtering all expenses of the logined user

        expenses=Expense.objects.filter(user=request.user)

        #filtering using the given query from the filtered expense above

        if query:

            expenses = expenses.filter(Q(title__icontains=query) | Q(category__icontains=query))


        return render(request,self.template_name,{"expenses":expenses})
    
    
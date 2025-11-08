from django.shortcuts import render,redirect
from django.views import View
from app1.forms import EmployeeModelForm
from app1.models import Employee
from django.http import HttpResponse
from django.contrib import messages
# Create your views here.
class HomeView(View):
    def get(self,request):
        employee=Employee.objects.all()
        return render(request,'index.html',{'employee':employee})
    
class RegisterView(View):
    def get(self,request):
        form=EmployeeModelForm()
        return render(request,'register.html',{'form':form})
    
    def post(self,request):
        form=EmployeeModelForm(request.POST)
        if form.is_valid():
            print(form.cleaned_data)
            Employee.objects.create(**form.cleaned_data)
            messages.success(request,"data added successfully")
            return redirect("home")
        else:
            messages.warning(request,"invalid input")
            return redirect("home")
        
class UpdateView(View):
    def get(self,request,**kwargs):
        emp=Employee.objects.get(id=kwargs.get("id"))
        form=EmployeeModelForm(instance=emp)
        return render(request,'update.html',{'form':form})

    def post(self,request,**kwargs):
        emp=Employee.objects.get(id=kwargs.get("id"))
        form=EmployeeModelForm(request.POST,instance=emp)
        if form.is_valid:
            form.save()
            messages.success(request,"data updated successfully")
            return redirect("home")
        else:
            messages.warning(request,'something went wrong try again')
            return redirect("home")
        
class DeleteView(View):
    def get(self,request,**kwargs):
        emp_id=kwargs.get('id')
        employee=Employee.objects.get(id=emp_id)
        employee.delete()
        messages.success(request,"data deleted")
        return redirect("home")

            

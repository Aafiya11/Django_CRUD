from django.shortcuts import render
from django.http import HttpResponse
from .forms import EmployeeForm
from django.shortcuts import redirect
from .models import Employee


# Create your views here.
#def index(request):
    #return render(request,'app\index.html')



# Create view.
def create_employee(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('app:list')
    else:
        form = EmployeeForm() 
    return render(request, 'app/create.html', {'form':form})


# list view
def employee_list(request):
    employee = Employee.objects.all()
    return render(request, 'app/list.html', {'employees':employee})

# updpate view
def update_employee(request, pk):
    employee = Employee.objects.get(id=pk)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)

        if form.is_valid():
            form.save()
            return redirect('app:list')
        
    else:
        form = EmployeeForm(instance=employee)
    return render(request, 'app/update.html', {'form':form})

# delete view

def delete_employee(request, pk):
    employee = Employee.objects.get(id= pk)
    if request.method == "POST":
        employee.delete()
        return redirect('app:list')
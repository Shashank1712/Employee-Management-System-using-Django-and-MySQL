from django.shortcuts import render, redirect
from .models import Employee
from .forms import EmployeeForm

def add_employee(request):
    form = EmployeeForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('view_employees')
    return render(request, 'add_employee.html', {'form': form})


def view_employees(request):
    employees = Employee.objects.all()
    return render(request, 'view_employees.html', {'employees': employees})


def update_employee(request, id):
    employee = Employee.objects.get(id=id)
    form = EmployeeForm(request.POST or None, instance=employee)
    if form.is_valid():
        form.save()
        return redirect('view_employees')
    return render(request, 'update_employee.html', {'form': form})


def delete_employee(request, id):
    employee = Employee.objects.get(id=id)
    employee.delete()
    return redirect('view_employees')

def home(request):
    return render(request, 'home.html')


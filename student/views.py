from django.shortcuts import render
from django.shortcuts import render, redirect
from .models import Student
from .forms import StudentForm
def add_student(request):
 form = StudentForm(request.POST or None)
 if form.is_valid():
    form.save()
    return redirect('view_students')
 return render(request, 'add_student.html', {'form': form})
def view_students(request):
    students = Student.objects.all()
    return render(request, 'view_students.html', {'students': students})
# Create your views here.
def update_student(request, id):
 student = Student.objects.get(id=id)
 form = StudentForm(request.POST or None, instance=student)
 if form.is_valid():
    form.save()
    return redirect('view_students')
 return render(request, 'update_student.html', {'form': form})

def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('view_students')

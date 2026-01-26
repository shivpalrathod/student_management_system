from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Student


@login_required
def dashboard(request):
    return render(request, 'dashboard.html')


@login_required
def add_student(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        age = request.POST.get("age")
        course = request.POST.get("course")

        # check duplicate email
        if Student.objects.filter(email=email).exists():
            messages.error(request, "Student with this email already exists")
            return redirect('/add/')

        Student.objects.create(
            name=name,
            email=email,
            age=age,
            course=course
        )

        messages.success(request, "Student added successfully")
        return redirect('/students/')

    return render(request, 'add_student.html')


@login_required
def list_students(request):
    students = Student.objects.all()
    return render(request, 'list_students.html', {'students': students})


@login_required
def edit_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == "POST":
        student.name = request.POST.get("name")
        student.email = request.POST.get("email")
        student.age = request.POST.get("age")
        student.course = request.POST.get("course")
        student.save()

        messages.success(request, "Student updated successfully")
        return redirect('/students/')

    return render(request, 'edit_student.html', {'student': student})

@login_required
def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()

    messages.success(request, "Student deleted successfully")
    return redirect('/students/')

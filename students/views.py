from django.shortcuts import render, redirect
from .models import Student


def dashboard(request):
    return render(request, 'dashboard.html')


def add_student(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        age = request.POST.get("age")
        course = request.POST.get("course")

        Student.objects.create(
            name=name,
            email=email,
            age=age,
            course=course
        )
        return redirect('/students/')

    return render(request, 'add_student.html')


def list_students(request):
    all_students = Student.objects.all()
    return render(request, 'list_students.html', {'students': all_students})


# ⭐ ADD THESE BELOW list_students()

def edit_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == "POST":
        student.name = request.POST.get("name")
        student.email = request.POST.get("email")
        student.age = request.POST.get("age")
        student.course = request.POST.get("course")
        student.save()
        return redirect('/students/')

    return render(request, 'edit_student.html', {'student': student})


def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('/students/')

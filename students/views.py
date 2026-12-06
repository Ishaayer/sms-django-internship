from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from departments.models import Department


def student_list(request):
    students = Student.objects.select_related("department").all()
    return render(request, "students/student_list.html", {
        "students": students
    })


def student_create(request):
    departments = Department.objects.all()

    if request.method == "POST":
        Student.objects.create(
            full_name=request.POST.get("full_name"),
            email=request.POST.get("email"),
            roll_number=request.POST.get("roll_number"),
            department_id=request.POST.get("department"),
            date_of_birth=request.POST.get("date_of_birth"),
            phone=request.POST.get("phone"),
            profile_image=request.FILES.get("profile_image"),
            is_active="is_active" in request.POST
        )
        return redirect("students:list")

    return render(request, "students/student_form.html", {
        "departments": departments
    })


def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, "students/student_detail.html", {
        "student": student
    })


def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    departments = Department.objects.all()

    if request.method == "POST":
        student.full_name = request.POST.get("full_name")
        student.email = request.POST.get("email")
        student.roll_number = request.POST.get("roll_number")
        student.department_id = request.POST.get("department")
        student.date_of_birth = request.POST.get("date_of_birth")
        student.phone = request.POST.get("phone")
        student.is_active = "is_active" in request.POST

        if request.FILES.get("profile_image"):
            student.profile_image = request.FILES.get("profile_image")

        student.save()
        return redirect("students:list")

    return render(request, "students/student_form.html", {
        "student": student,
        "departments": departments
    })
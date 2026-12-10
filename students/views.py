
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Student
from .forms import StudentSearchForm, StudentForm
from departments.models import Department


def student_list(request):
    form = StudentSearchForm(request.GET or None)

    students = Student.objects.select_related("department")

    if form.is_valid():
        query = form.cleaned_data["q"]
        department = form.cleaned_data["department"]
        status = form.cleaned_data["status"]

        if query:
            students = students.filter(
                Q(full_name__icontains=query) |
                Q(email__icontains=query) |
                Q(roll_number__icontains=query)
            )

        if department:
            students = students.filter(department=department)

        if status == "active":
            students = students.filter(is_active=True)
        elif status == "inactive":
            students = students.filter(is_active=False)

    students = students.order_by("full_name")

    return render(request, "students/student_list.html", {
        "students": students,
        "total_students": students.count(),
        "form": form,
    })


def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect("students:list")
    else:
        form = StudentForm()

    return render(request, "students/student_form.html", {
        "form": form,
        "title": "Add Student",
    })


def student_detail(request, pk):
    student = get_object_or_404(
        Student.objects.select_related("department"),
        pk=pk
    )

    enrollments = student.enrollments.select_related("course").all()

    return render(request, "students/student_detail.html", {
        "student": student,
        "enrollments": enrollments
    })


def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == "POST":
        form = StudentForm(request.POST, request.FILES, instance=student)

        if form.is_valid():
            form.save()
            return redirect("students:detail", pk=student.pk)
    else:
        form = StudentForm(instance=student)

    context = {
        "form": form,
        "student": student,
        "title": "Edit Student",
    }

    return render(request, "students/student_form.html", context)

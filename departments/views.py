
from django.contrib import messages
from django.db.models import Count, Q
from django.db.models.deletion import ProtectedError
from django.shortcuts import render, redirect, get_object_or_404

from .models import Department
from .forms import DepartmentForm, DepartmentSearchForm

def department_list(request):
    form = DepartmentSearchForm(request.GET or None)

    departments = Department.objects.annotate(
        student_count=Count("students", distinct=True),
        course_count=Count("courses", distinct=True)
    )

    if form.is_valid():
        query = form.cleaned_data["q"]

        if query:
            departments = departments.filter(
                Q(name__icontains=query) |
                Q(code__icontains=query)
            )

    return render(request, "departments/department_list.html", {
        "departments": departments,
        "form": form,
    })

def department_create(request):
    if request.method == "POST":
        form = DepartmentForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Department created successfully.")
            return redirect("departments:list")
    else:
        form = DepartmentForm()

    return render(request, "departments/department_form.html", {
        "form": form
    })

def department_detail(request, pk):
    department = get_object_or_404(Department, pk=pk)

    students = department.students.all().order_by("full_name")
    courses = department.courses.all().order_by("title")

    return render(request, "departments/department_detail.html", {
        "department": department,
        "students": students,
        "courses": courses,
    })

def department_update(request, pk):
    department = get_object_or_404(Department, pk=pk)

    if request.method == "POST":
        form = DepartmentForm(request.POST, instance=department)

        if form.is_valid():
            form.save()
            messages.success(request, "Department updated successfully.")
            return redirect("departments:detail", pk=department.pk)
    else:
        form = DepartmentForm(instance=department)

    return render(request, "departments/department_form.html", {
        "form": form,
        "department": department
    })

def department_delete(request, pk):
    department = get_object_or_404(Department, pk=pk)

    if request.method == "POST":
        try:
            department.delete()
        except ProtectedError:
            messages.error(
                request,
                f"Cannot delete {department.name}: students are still assigned to it."
            )
            return redirect("departments:detail", pk=department.pk)

        messages.success(
            request,
            f"Department {department.name} was deleted."
        )
        return redirect("departments:list")

    context = {
        "department": department,
        "student_count": department.students.count(),
        "course_count": department.courses.count(),
    }

    return render(
        request,
        "departments/department_confirm_delete.html",
        context
    )
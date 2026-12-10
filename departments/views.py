
from django.shortcuts import render, redirect
from django.db.models import Count
from .models import Department


def department_list(request):
    departments = Department.objects.annotate(
        student_count=Count("students", distinct=True),
        course_count=Count("courses", distinct=True)
    )

    return render(request, "departments/department_list.html", {
        "departments": departments
    })


def department_create(request):
    errors = {}

    values = {
        "name": "",
        "code": "",
        "description": "",
    }

    if request.method == "POST":
        values = {
            "name": request.POST.get("name", "").strip(),
            "code": request.POST.get("code", "").strip(),
            "description": request.POST.get("description", "").strip(),
        }

        name = values["name"]
        code = values["code"]

        # Validate department name
        if not name:
            errors["name"] = "Name is required."
        elif len(name) > 100:
            errors["name"] = "Name cannot exceed 100 characters."
        elif Department.objects.filter(name__iexact=name).exists():
            errors["name"] = "A department with this name already exists."

        # Validate department code
        if not code:
            errors["code"] = "Code is required."
        elif len(code) > 20:
            errors["code"] = "Code cannot exceed 20 characters."
        elif Department.objects.filter(code__iexact=code).exists():
            errors["code"] = "A department with this code already exists."

        # Create department if there are no errors
        if not errors:
            Department.objects.create(
                name=name,
                code=code,
                description=values["description"],
            )

            return redirect("departments:list")

    return render(request, "departments/department_form.html", {
        "errors": errors,
        "values": values,
    })

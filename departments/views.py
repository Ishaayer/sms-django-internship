from django.shortcuts import render, redirect
from .models import Department

def department_list(request):
    departments = Department.objects.all()

    return render(request, "departments/department_list.html", {
        "departments": departments
    })


def department_create(request):
    if request.method == "POST":
        name = request.POST.get("name")
        code = request.POST.get("code")
        description = request.POST.get("description")

        Department.objects.create(
            name=name,
            code=code,
            description=description
        )

        return redirect("departments:list")

    return render(request, "departments/department_form.html")
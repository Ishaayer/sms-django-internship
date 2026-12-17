
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Count, Q
from django.core.paginator import Paginator

from .models import Course, Enrollment
from .forms import (
    CourseForm,
    CourseSearchForm,
    EnrollmentForm,
    EnrollmentSearchForm,
)


ITEMS_PER_PAGE = 10

SORT_OPTIONS = {
    "title": "title",
    "code": "code",
    "credits": "credit_hours",
    "newest": "-created_at",
    "popular": "-enrollment_count",
}


def course_list(request):
    form = CourseSearchForm(request.GET or None)

    courses = Course.objects.select_related("department").annotate(
        enrollment_count=Count("enrollments")
    )

    sort = "title"

    if form.is_valid():
        data = form.cleaned_data

        query = data["q"]
        department = data["department"]

        if query:
            courses = courses.filter(
                Q(title__icontains=query) |
                Q(code__icontains=query)
            )

        if department:
            courses = courses.filter(department=department)

        sort = data["sort"] or "title"

    courses = courses.order_by(SORT_OPTIONS[sort], "id")

    paginator = Paginator(courses, ITEMS_PER_PAGE)

    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    page_range = list(
        paginator.get_elided_page_range(
            page_obj.number,
            on_each_side=2,
            on_ends=1
        )
    )

    params = request.GET.copy()
    params.pop("page", None)

    querystring = params.urlencode()

    context = {
        "form": form,
        "page_obj": page_obj,
        "page_range": page_range,
        "total_courses": paginator.count,
        "querystring": f"{querystring}&" if querystring else "",
        "sort": sort,
    }

    return render(request, "courses/course_list.html", context)


def course_create(request):
    if request.method == "POST":
        form = CourseForm(request.POST)
        if form.is_valid():
            course = form.save()
            messages.success(
                request,
                f"Course {course.title} was created successfully."
            )
            return redirect("courses:detail", pk=course.pk)
    else:
        form = CourseForm()

    return render(request, "courses/course_form.html", {
        "form": form,
        "title": "Add Course",
    })


def course_detail(request, pk):
    course = get_object_or_404(
        Course.objects.select_related("department"),
        pk=pk
    )
    enrollments = course.enrollments.select_related(
        "student"
    ).order_by("student__full_name")

    return render(request, "courses/course_detail.html", {
        "course": course,
        "enrollments": enrollments,
    })


def course_update(request, pk):
    course = get_object_or_404(Course, pk=pk)

    if request.method == "POST":
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                f"Course {course.title} was updated successfully."
            )
            return redirect("courses:detail", pk=course.pk)
    else:
        form = CourseForm(instance=course)

    return render(request, "courses/course_form.html", {
        "form": form,
        "course": course,
        "title": "Edit Course",
    })


def course_delete(request, pk):
    course = get_object_or_404(Course, pk=pk)

    if request.method == "POST":
        course_title = course.title
        course.delete()
        messages.success(
            request,
            f"Course {course_title} and its enrollments were deleted successfully."
        )
        return redirect("courses:list")

    return render(request, "courses/course_confirm_delete.html", {
        "course": course,
        "enrollment_count": course.enrollments.count(),
    })


def enrollment_list(request):
    form = EnrollmentSearchForm(request.GET or None)

    enrollments = Enrollment.objects.select_related(
        "student", "course"
    ).order_by("-enrolled_at")

    if form.is_valid():
        query = form.cleaned_data["q"]
        status = form.cleaned_data["status"]

        if query:
            enrollments = enrollments.filter(
                Q(student__full_name__icontains=query) |
                Q(course__title__icontains=query) |
                Q(course__code__icontains=query)
            )

        if status:
            enrollments = enrollments.filter(status=status)

    paginator = Paginator(enrollments, ITEMS_PER_PAGE)

    page_obj = paginator.get_page(request.GET.get("page"))

    page_range = list(
        paginator.get_elided_page_range(
            page_obj.number,
            on_each_side=2,
            on_ends=1
        )
    )

    params = request.GET.copy()
    params.pop("page", None)

    querystring = params.urlencode()

    return render(request, "courses/enrollment_list.html", {
        "form": form,
        "page_obj": page_obj,
        "page_range": page_range,
        "total_enrollments": paginator.count,
        "querystring": f"{querystring}&" if querystring else "",
    })


def enrollment_detail(request, pk):
    enrollment = get_object_or_404(
        Enrollment.objects.select_related("student", "course"),
        pk=pk
    )

    return render(request, "courses/enrollment_detail.html", {
        "enrollment": enrollment,
    })


def enrollment_create(request):
    if request.method == "POST":
        form = EnrollmentForm(request.POST)
        if form.is_valid():
            enrollment = form.save()
            messages.success(
                request,
                "Enrollment created successfully."
            )
            return redirect("courses:enrollment_list")
    else:
        form = EnrollmentForm()

    return render(request, "courses/enrollment_form.html", {
        "form": form,
        "title": "Create Enrollment",
    })


def enrollment_update(request, pk):
    enrollment = get_object_or_404(Enrollment, pk=pk)

    if request.method == "POST":
        form = EnrollmentForm(request.POST, instance=enrollment)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Enrollment updated successfully."
            )
            return redirect("courses:enrollment_list")
    else:
        form = EnrollmentForm(instance=enrollment)

    return render(request, "courses/enrollment_form.html", {
        "form": form,
        "enrollment": enrollment,
        "title": "Edit Enrollment",
    })


def enrollment_delete(request, pk):
    enrollment = get_object_or_404(
        Enrollment.objects.select_related("student", "course"),
        pk=pk
    )

    if request.method == "POST":
        enrollment.delete()
        messages.success(
            request,
            "Enrollment deleted successfully."
        )
        return redirect("courses:enrollment_list")

    return render(
        request,
        "courses/enrollment_confirm_delete.html",
        {"enrollment": enrollment}
    )

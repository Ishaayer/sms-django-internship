
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)
from django.db.models import Q
from django.db.models.functions import Lower
from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse, reverse_lazy

from .models import Student
from .forms import StudentSearchForm, StudentForm


ITEMS_PER_PAGE = 10

SORT_OPTIONS = {
    "name": "full_name",
    "-name": "-full_name",
    "newest": "-joined_at",
    "oldest": "joined_at",
    "roll": "roll_number",
}


class StudentListView(ListView):
    model = Student
    template_name = "students/student_list.html"
    context_object_name = "students"
    paginate_by = ITEMS_PER_PAGE

    def get_queryset(self):
        self.form = StudentSearchForm(self.request.GET or None)
        self.sort = "name"

        students = Student.objects.select_related("department")

        if self.form.is_valid():
            data = self.form.cleaned_data

            query = data["q"]
            department = data["department"]
            status = data["status"]

            if query:
                students = students.filter(
                    Q(full_name__icontains=query)
                    | Q(email__icontains=query)
                    | Q(roll_number__icontains=query)
                )

            if department:
                students = students.filter(department=department)

            if status == "active":
                students = students.filter(is_active=True)
            elif status == "inactive":
                students = students.filter(is_active=False)

            self.sort = data["sort"] or "name"

        if self.sort in ("name", "-name"):
            return students.order_by(
                Lower("full_name")
                if self.sort == "name"
                else Lower("full_name").desc(),
                "id",
            )

        return students.order_by(SORT_OPTIONS[self.sort], "id")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        paginator = context["paginator"]
        page_obj = context["page_obj"]

        context["form"] = self.form

        context["page_range"] = list(
            paginator.get_elided_page_range(
                page_obj.number,
                on_each_side=2,
                on_ends=1,
            )
        )

        context["total_students"] = paginator.count

        params = self.request.GET.copy()
        params.pop("page", None)

        querystring = params.urlencode()

        context["querystring"] = (
            f"{querystring}&" if querystring else ""
        )

        context["sort"] = self.sort

        return context


class StudentDetailView(DetailView):
    model = Student
    template_name = "students/student_detail.html"
    context_object_name = "student"

    def get_queryset(self):
        return Student.objects.select_related("department")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["enrollments"] = (
            self.object.enrollments.select_related("course").all()
        )

        return context


class StudentCreateView(SuccessMessageMixin, CreateView):
    model = Student
    form_class = StudentForm
    template_name = "students/student_form.html"
    success_url = reverse_lazy("students:list")
    success_message = "Student %(full_name)s was created successfully."

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "Add Student"
        return context


class StudentUpdateView(UpdateView):
    model = Student
    form_class = StudentForm
    template_name = "students/student_form.html"
    context_object_name = "student"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "Edit Student"
        return context

    def form_valid(self, form):
        response = super().form_valid(form)

        messages.success(
            self.request,
            f"Student {self.object.full_name} was updated successfully.",
        )

        return response

    def get_success_url(self):
        return reverse("students:detail", kwargs={"pk": self.object.pk})


class StudentDeleteView(DeleteView):
    model = Student
    template_name = "students/student_confirm_delete.html"
    context_object_name = "student"
    success_url = reverse_lazy("students:list")

    def form_valid(self, form):
        student_name = self.object.full_name

        messages.success(
            self.request,
            f"Student {student_name} and their enrollments were deleted successfully.",
        )

        return super().form_valid(form)

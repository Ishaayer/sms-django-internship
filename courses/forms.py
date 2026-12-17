
from django import forms
from departments.models import Department
from .models import Course, Enrollment


INPUT = (
    "block w-full rounded-lg border border-slate-300 bg-white "
    "px-3 py-2 text-sm text-slate-900"
)


class CourseSearchForm(forms.Form):

    SORT_CHOICES = [
        ("title", "Title (A-Z)"),
        ("code", "Course code"),
        ("credits", "Credit hours"),
        ("newest", "Newest first"),
        ("popular", "Most enrollments"),
    ]

    q = forms.CharField(
        required=False,
        max_length=100,
        label="Search",
        widget=forms.TextInput(
            attrs={
                "class": INPUT,
                "placeholder": "Search by course title or code"
            }
        ),
    )

    department = forms.ModelChoiceField(
        queryset=Department.objects.order_by("name"),
        required=False,
        empty_label="All departments",
        widget=forms.Select(attrs={"class": INPUT}),
    )

    sort = forms.ChoiceField(
        choices=SORT_CHOICES,
        required=False,
        widget=forms.Select(attrs={"class": INPUT}),
    )

    def clean_q(self):
        return self.cleaned_data["q"].strip()


class CourseForm(forms.ModelForm):

    class Meta:
        model = Course
        fields = [
            "title",
            "code",
            "department",
            "description",
            "credit_hours",
        ]

        widgets = {
            "title": forms.TextInput(attrs={"class": INPUT}),
            "code": forms.TextInput(attrs={"class": INPUT}),
            "department": forms.Select(attrs={"class": INPUT}),
            "description": forms.Textarea(
                attrs={"class": INPUT, "rows": 4}
            ),
            "credit_hours": forms.NumberInput(
                attrs={"class": INPUT, "min": 1, "max": 6}
            ),
        }

    def clean_code(self):
        code = self.cleaned_data["code"].strip()

        existing = Course.objects.filter(code__iexact=code)

        if self.instance.pk:
            existing = existing.exclude(pk=self.instance.pk)

        if existing.exists():
            raise forms.ValidationError(
                "A course with this code already exists."
            )

        return code

    def clean_credit_hours(self):
        credit_hours = self.cleaned_data["credit_hours"]

        if not 1 <= credit_hours <= 6:
            raise forms.ValidationError(
                "Credit hours must be between 1 and 6."
            )

        return credit_hours


class EnrollmentSearchForm(forms.Form):

    q = forms.CharField(
        required=False,
        max_length=100,
        label="Search",
        widget=forms.TextInput(attrs={
            "class": INPUT,
            "placeholder": "Search by student name or course",
        }),
    )

    status = forms.ChoiceField(
        required=False,
        choices=[("", "All statuses")] + list(Enrollment.Status.choices),
        widget=forms.Select(attrs={"class": INPUT}),
    )

    def clean_q(self):
        return self.cleaned_data["q"].strip()


class EnrollmentForm(forms.ModelForm):

    class Meta:
        model = Enrollment
        fields = ["student", "course", "status"]

        widgets = {
            "student": forms.Select(attrs={"class": INPUT}),
            "course": forms.Select(attrs={"class": INPUT}),
            "status": forms.Select(attrs={"class": INPUT}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["student"].queryset = (
            self.fields["student"].queryset.filter(
                is_active=True
            ).order_by("full_name")
        )

        self.fields["course"].queryset = (
            self.fields["course"].queryset.order_by("title")
        )

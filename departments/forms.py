
from django import forms
from .models import Department

class DepartmentSearchForm(forms.Form):
    q = forms.CharField(
        required=False,
        max_length=100,
        label="Search",
        widget=forms.TextInput(attrs={
            "class": (
                "w-full rounded-lg border border-gray-300 "
                "px-3 py-2"
            ),
            "placeholder": "Search by department name or code",
        }),
    )

    def clean_q(self):
        return self.cleaned_data["q"].strip()

class DepartmentForm(forms.ModelForm):

    class Meta:
        model = Department
        fields = ["name", "code", "description"]

        widgets = {
            "name": forms.TextInput(attrs={
                "class": "w-full border border-gray-300 rounded px-3 py-2"
            }),
            "code": forms.TextInput(attrs={
                "class": "w-full border border-gray-300 rounded px-3 py-2"
            }),
            "description": forms.Textarea(attrs={
                "class": "w-full border border-gray-300 rounded px-3 py-2",
                "rows": 4
            }),
        }

    def clean_name(self):
        name = self.cleaned_data["name"].strip()

        existing = Department.objects.filter(name__iexact=name)

        if self.instance.pk:
            existing = existing.exclude(pk=self.instance.pk)

        if existing.exists():
            raise forms.ValidationError(
                "A department with this name already exists."
            )

        return name

    def clean_code(self):
        code = self.cleaned_data["code"].strip()

        existing = Department.objects.filter(code__iexact=code)

        if self.instance.pk:
            existing = existing.exclude(pk=self.instance.pk)

        if existing.exists():
            raise forms.ValidationError(
                "A department with this code already exists."
            )

        return code
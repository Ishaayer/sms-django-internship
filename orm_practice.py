
"""ORM practice for Week 2.

Run one function at a time:
python manage.py shell -c "from orm_practice import *; print(b1())"
"""

from datetime import date

from django.db import connection
from django.db.models import Avg, Count, F, Max, Min, Q, Sum
from django.test.utils import CaptureQueriesContext
from django.utils import timezone

from courses.models import Course, Enrollment
from departments.models import Department
from students.models import Student


def count_queries(func):
    """Helper: returns how many SQL queries func() ran."""
    with CaptureQueriesContext(connection) as ctx:
        list(func())
    return len(ctx)


# ============================================================
# BASIC QUERIES (B1-B8)
# ============================================================

def b1():
    """B1 - Retrieve all students."""
    return Student.objects.all()


def b2():
    """B2 - Retrieve only active students."""
    return Student.objects.filter(is_active=True)


def b3():
    """B3 - Retrieve all students in the department whose code is CS."""
    return Student.objects.filter(department__code="C042")


def b4():
    """B4 - Return all students ordered by full name and roll number."""
    return Student.objects.order_by("full_name", "roll_number")


def b5():
    """B5 - Retrieve students who joined after 1 January of the current year."""
    current_year = timezone.localdate().year

    return Student.objects.filter(
        joined_at__date__gt=date(current_year, 1, 1)
    )


def b6(roll_number):
    """B6 - Fetch one student by roll number using get(). Handle DoesNotExist safely."""
    try:
        return Student.objects.get(roll_number=roll_number)
    except Student.DoesNotExist:
        return "Student not found."


def b7():
    """B7 - Find students whose full name contains an 'a' (case-insensitive)."""
    return Student.objects.filter(full_name__icontains="a")


def b8():
    """B8 - Retrieve the 5 most recently joined students."""
    return Student.objects.order_by("-joined_at")[:5]


# ============================================================
# INTERMEDIATE QUERIES (I1-I8)
# ============================================================

def i1():
    """I1 - Count the students in each department."""
    return Department.objects.annotate(
        student_count=Count("students")
    ).values("name", "student_count")


def i2():
    """I2 - Retrieve all courses belonging to the CS department."""
    return Course.objects.filter(department__code="C042")


def i3(course_code):
    """I3 - Find all students enrolled in one specific course."""
    return Student.objects.filter(
        enrollments__course__code=course_code
    ).distinct()


def i4():
    """I4 - Count the enrollments of every course."""
    return Course.objects.annotate(
        enrollment_count=Count("enrollments")
    )


def i5():
    """I5 - Retrieve students who have no enrollments."""
    return Student.objects.filter(enrollments__isnull=True)


def i6():
    """I6 - Find students who have at least one completed enrollment, without duplicates."""
    return Student.objects.filter(
        enrollments__status=Enrollment.Status.COMPLETED
    ).distinct()


def i7():
    """I7 - Retrieve departments that have no courses."""
    return Department.objects.filter(courses__isnull=True)


def i8():
    """I8 - Calculate the total credit hours offered by each department."""
    return Department.objects.annotate(
        total_credit_hours=Sum("courses__credit_hours", default=0)
    ).values("name", "total_credit_hours")


# ============================================================
# ADVANCED QUERIES (A1-A12)
# ============================================================


def a1():
    """A1 - Find students who are inactive or belong to department MATH."""
    return Student.objects.filter(
        Q(is_active=False) | Q(department__code="M045")
    )


def a2():
    """A2 - Find active students whose name starts with A and who are not in CS."""
    return Student.objects.filter(
        Q(is_active=True)
        & Q(full_name__istartswith="A")
        & ~Q(department__code="C042")
    )


def a3():
    """A3 - Add 1 credit hour to every CS course using F(), print rows updated, then revert."""
    updated = Course.objects.filter(
        department__code="C042"
    ).update(
        credit_hours=F("credit_hours") + 1
    )

    print("Rows updated:", updated)

    Course.objects.filter(
        department__code="C042"
    ).update(
        credit_hours=F("credit_hours") - 1
    )

    return updated



def a4():
    """A4 - Annotate each course with credits_doubled and order by it descending."""
    return Course.objects.annotate(
        credits_doubled=F("credit_hours") * 2
    ).order_by("-credits_doubled")


def a5():
    """A5 - Return count, average, minimum and maximum of credit_hours over all courses."""
    return Course.objects.aggregate(
        total_count=Count("id"),
        average=Avg("credit_hours"),
        minimum=Min("credit_hours"),
        maximum=Max("credit_hours")
    )


def a6():
    """A6 - Find courses that have more than 3 enrollments."""
    return Course.objects.annotate(
        enrollment_count=Count("enrollments")
    ).filter(enrollment_count__gt=3)


def a7():
    """A7 - Find the top 3 courses by number of enrollments."""
    return Course.objects.annotate(
        enrollment_count=Count("enrollments")
    ).order_by("-enrollment_count")[:3]


# A8 - select_related()

def a8_without_optimization():
    """A8 - Retrieve every student's name and department name without optimization."""
    students = Student.objects.all()

    return [
        (student.full_name, student.department.name)
        for student in students
    ]


def a8():
    """A8 - Retrieve every student's name and department name using select_related()."""
    students = Student.objects.select_related("department")

    return [
        (student.full_name, student.department.name)
        for student in students
    ]


# A9 - prefetch_related()

def a9_without_optimization():
    """A9 - Retrieve every student's enrolled course titles without optimization."""
    students = Student.objects.all()

    return [
        (
            student.full_name,
            [
                enrollment.course.title
                for enrollment in student.enrollments.all()
            ]
        )
        for student in students
    ]


def a9():
    """A9 - Retrieve every student's enrolled course titles using prefetch_related()."""
    students = Student.objects.prefetch_related(
        "enrollments__course"
    )

    return [
        (
            student.full_name,
            [
                enrollment.course.title
                for enrollment in student.enrollments.all()
            ]
        )
        for student in students
    ]


def a10(department_code, course_code, roll_number):
    """A10 - From one Department get its students and courses; from one Course get its enrollments; from one Student get its enrollments."""
    department = Department.objects.get(code=department_code)
    course = Course.objects.get(code=course_code)
    student = Student.objects.get(roll_number=roll_number)

    return {
        "department_students": department.students.all(),
        "department_courses": department.courses.all(),
        "course_enrollments": course.enrollments.all(),
        "student_enrollments": student.enrollments.all(),
    }


def a11():
    """A11 - Find students with 2 or more enrollments that are not dropped."""
    return Student.objects.annotate(
        valid_enrollments=Count(
            "enrollments",
            filter=~Q(enrollments__status=Enrollment.Status.DROPPED)
        )
    ).filter(valid_enrollments__gte=2)


def a12():
    """A12 - Calculate average course credit hours per department using values() and annotate()."""
    return Course.objects.values(
        "department__name"
    ).annotate(
        average_credit_hours=Avg("credit_hours")
    )


# ============================================================
# SAMPLE PRINTED RESULTS
# ============================================================

# B1: Retrieved 23 students.
# B2: Retrieved 19 active students.
# B3: Retrieved 4 Computer Science students (department code C042).

# I1: Department student counts:
#     isha: 0, Business Administration: 6,
#     Computer Science: 4, Electrical Engineering: 8,
#     Mathematics: 5.

# A5: {'total_count': 8, 'average': 3.25,
#      'minimum': 2, 'maximum': 5}

# I4: Retrieved 8 courses with enrollment counts:
#     7, 4, 6, 0, 4, 0, 2, 2.
# I5: Retrieved 8 students with no enrollments.
# I6: Returned [] because no completed enrollments exist.
# I7: Retrieved the department 'isha' because it has no courses.

# A6: Retrieved 4 courses with more than 3 enrollments.
# A7: Top 3 courses: Computer Network (7),
#     Finance (6), Database (4).
# A10: Retrieved 4 department students, 2 department courses,
#      7 course enrollments, and 2 student enrollments.
# A11: Retrieved 8 students with at least 2 non-dropped enrollments.
# A12: Average credit hours:
#      Business Administration: 3.0,
#      Computer Science: 3.0,
#      Electrical Engineering: 3.5,
#      Mathematics: 3.5.


# A8 AND A9 QUERY COUNT EVIDENCE
# ============================================================

if __name__ == "__main__":

    print("\n--- A8: select_related() Query Comparison ---")
    print(
        "Without select_related:",
        count_queries(a8_without_optimization)
    )
    print(
        "With select_related:",
        count_queries(a8)
    )

    print("\n--- A9: prefetch_related() Query Comparison ---")
    print(
        "Without prefetch_related:",
        count_queries(a9_without_optimization)
    )
    print(
        "With prefetch_related:",
        count_queries(a9)
    )

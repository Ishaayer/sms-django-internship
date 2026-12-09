

from datetime import date

from django.db import connection
from django.db.models import Avg, Count, F, Max, Min, Q, Sum
from django.test.utils import CaptureQueriesContext
from django.utils import timezone

from courses.models import Course, Enrollment
from departments.models import Department
from students.models import Student

def count_queries(func):
    """Return how many database queries func() executes."""
    with CaptureQueriesContext(connection) as ctx:
        func()
    return len(ctx)


def b1():
    """B1 - Retrieve all students."""
    return Student.objects.all()


def b2():
    """B2 - Retrieve only active students."""
    return Student.objects.filter(is_active=True)



def b3():
    """B3 - Retrieve students in the CS department."""
    return Student.objects.filter(department__code="CS")


def b4():
    """B4 - Order students by full name and roll number."""
    return Student.objects.order_by("full_name", "roll_number")



def b5():
    """B5 - Retrieve students who joined after January 1."""
    current_year = timezone.localdate().year
    return Student.objects.filter(
        joined_at__date__gt=date(current_year, 1, 1)
    )



def b6(roll_number):
    """B6 - Fetch one student by roll number safely."""
    try:
        return Student.objects.get(roll_number=roll_number)
    except Student.DoesNotExist:
        return "Student not found."



def b7():
    """B7 - Find students whose full name contains 'a'."""
    return Student.objects.filter(full_name__icontains="a")



def b8():
    """B8 - Retrieve the 5 most recently joined students."""
    return list(Student.objects.order_by("-joined_at")[:5])


# I1 - Count students in each department
def i1():
    """I1 - Count the students in each department."""
    return Department.objects.annotate(
        student_count=Count("students")
    ).values("name", "student_count")


# I2 - Retrieve all courses belonging to CS department
def i2():
    """I2 - Retrieve all courses in the CS department."""
    return Course.objects.filter(department__code="CS")


# I3 - Find all students enrolled in a specific course
def i3(course_code):
    """I3 - Find students enrolled in a specific course."""
    return Student.objects.filter(
        enrollments__course__code=course_code
    ).distinct()


# I4 - Count enrollments of every course
def i4():
    """I4 - Count enrollments for every course."""
    return Course.objects.annotate(
        enrollment_count=Count("enrollments")
    )


# I5 - Retrieve students who have no enrollments
def i5():
    """I5 - Retrieve students who have no enrollments."""
    return Student.objects.filter(enrollments__isnull=True)


# I6 - Find students with at least one completed enrollment
def i6():
    """I6 - Find students with completed enrollments."""
    return Student.objects.filter(
        enrollments__status=Enrollment.Status.COMPLETED
    ).distinct()


# I7 - Retrieve departments that have no courses
def i7():
    """I7 - Retrieve departments that have no courses."""
    return Department.objects.filter(courses__isnull=True)


# I8 - Calculate total credit hours for each department
def i8():
    """I8 - Calculate total credit hours offered by each department."""
    return Department.objects.annotate(
        total_credit_hours=Sum("courses__credit_hours", default=0)
    ).values("name", "total_credit_hours")


# A1 - Students who are inactive OR belong to MATH
def a1():
    """A1 - Find inactive students or students in MATH."""
    return Student.objects.filter(
        Q(is_active=False) | Q(department__code="MATH")
    )


# A2 - Active students whose name starts with A and are NOT in CS
def a2():
    """A2 - Find active students whose name starts with A and are not in CS."""
    return Student.objects.filter(
        Q(full_name__istartswith="A") &
        Q(is_active=True) &
        ~Q(department__code="CS")
    )


# A3 - Add 1 credit hour to every CS course, then revert
def a3():
    """A3 - Update CS courses using F() and revert the change."""
    updated = Course.objects.filter(
        department__code="CS"
    ).update(
        credit_hours=F("credit_hours") + 1
    )

    print("Rows updated:", updated)

    Course.objects.filter(
        department__code="CS"
    ).update(
        credit_hours=F("credit_hours") - 1
    )

    return updated


# A4 - Double the credit hours using F()
def a4():
    """A4 - Annotate courses with doubled credit hours."""
    return Course.objects.annotate(
        credits_doubled=F("credit_hours") * 2
    ).order_by("-credits_doubled")


# A5 - Aggregate course credit hours
def a5():
    """A5 - Calculate count, average, minimum and maximum credit hours."""
    return Course.objects.aggregate(
        total_count=Count("id"),
        average=Avg("credit_hours"),
        minimum=Min("credit_hours"),
        maximum=Max("credit_hours")
    )


# A6 - Courses with more than 3 enrollments
def a6():
    """A6 - Find courses with more than 3 enrollments."""
    return Course.objects.annotate(
        enrollment_count=Count("enrollments")
    ).filter(enrollment_count__gt=3)


# A7 - Top 3 courses by enrollment count
def a7():
    """A7 - Find the top 3 courses by enrollment count."""
    return Course.objects.annotate(
        enrollment_count=Count("enrollments")
    ).order_by("-enrollment_count")[:3]


# A8 - Optimize queries using select_related()
def a8():
    """A8 - Display student names and department names using one query."""
    return list(
        Student.objects.select_related("department").values_list(
            "full_name", "department__name"
        )
    )


# A9 - Optimize queries using prefetch_related()
def a9():
    """A9 - Display each student's enrolled course titles."""
    students = Student.objects.prefetch_related(
        "enrollments__course"
    )

    return [
        (
            student.full_name,
            [enrollment.course.title for enrollment in student.enrollments.all()]
        )
        for student in students
    ]


# A10 - Reverse ForeignKey relationships
def a10(department_code, course_code, roll_number):
    """A10 - Retrieve reverse relationships from four model managers."""
    department = Department.objects.get(code=department_code)
    course = Course.objects.get(code=course_code)
    student = Student.objects.get(roll_number=roll_number)

    return {
        "department_students": department.students.all(),
        "department_courses": department.courses.all(),
        "course_enrollments": course.enrollments.all(),
        "student_enrollments": student.enrollments.all(),
    }


# A11 - Active students with at least 2 non-dropped enrollments
def a11():
    """A11 - Find active students with at least 2 non-dropped enrollments."""
    return Student.objects.annotate(
        valid_enrollments=Count(
            "enrollments",
            filter=~Q(enrollments__status=Enrollment.Status.DROPPED)
        )
    ).filter(
        valid_enrollments__gte=2,
        is_active=True
    )


# A12 - Average credit hours per department
def a12():
    """A12 - Calculate average course credit hours per department."""
    return Course.objects.values(
        "department__name"
    ).annotate(
        average_credit_hours=Avg("credit_hours")
    )
if __name__ == "__main__":
    print("A8 query count:", count_queries(a8))
    print("A9 query count:", count_queries(a9))

from django.urls import path
from . import views

app_name = "courses"

urlpatterns = [
    # Course URLs
    path("", views.course_list, name="list"),
    path("create/", views.course_create, name="create"),
    path("<int:pk>/", views.course_detail, name="detail"),
    path("<int:pk>/edit/", views.course_update, name="update"),
    path("<int:pk>/delete/", views.course_delete, name="delete"),

    # Enrollment URLs
    path("enrollments/", views.enrollment_list, name="enrollment_list"),
    path("enrollments/<int:pk>/", views.enrollment_detail, name="enrollment_detail"),
    path("enrollments/create/", views.enrollment_create, name="enrollment_create"),
    path("enrollments/<int:pk>/edit/", views.enrollment_update, name="enrollment_update"),
    path("enrollments/<int:pk>/delete/", views.enrollment_delete, name="enrollment_delete"),

]

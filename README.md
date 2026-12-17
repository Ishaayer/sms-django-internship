# Student Management System

## 1. Project Description

The Student Management System is a Django-based web application developed during the Django Internship Program.

It manages students, departments, courses, and enrollments through Django Admin and custom frontend pages.

The project includes database relationships, Django ORM queries, reusable templates, responsive layouts, search and filtering, form validation, profile image uploads, and static file configuration using WhiteNoise.

## 2. Tech Stack

- Python
- Django
- SQLite
- Django Jazzmin
- HTML and Tailwind CSS
- JavaScript
- WhiteNoise
- Pillow
- Git and GitHub

## 3. Setup Instructions

### Clone the Repository

```bash
git clone https://github.com/Ishaayer/sms-django-internship.git
cd sms-django-internship
```

### Create a Virtual Environment

```bash
python -m venv venv
```

### Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Apply Migrations

```bash
python manage.py migrate
```

### Create a Superuser

```bash
python manage.py createsuperuser
```

### Run the Development Server

```bash
python manage.py runserver
```

Open the application:

- Frontend: http://127.0.0.1:8000/
- Django Admin: http://127.0.0.1:8000/admin/

## 4. Project Structure

```text
sms_project/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── views.py
│   ├── asgi.py
│   └── wsgi.py
│
├── students/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   └── urls.py
│
├── departments/
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── courses/
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── includes/
│   ├── students/
│   ├── departments/
│   └── courses/
│
├── static/
│   ├── css/
│   ├── js/
│   └── img/
│
├── docs/
│   ├── screenshots/
│   └── orm_shell_log.md
│
├── orm_practice.py
├── manage.py
├── requirements.txt
└── README.md
```

## 5. Model Overview

### Department
Stores department information. A department can have multiple students and courses.

### Student
Stores student information and connects each student to a department.

### Course
Stores course information and connects each course to a department.

### Enrollment
Connects students and courses and stores enrollment details, including enrollment status.

## 6. Week 1 Implementation

- Customized the Django Admin interface using Jazzmin.
- Updated the admin theme, navbar, sidebar, and branding.
- Added sample departments, students, courses, and enrollments.
- Added student profile images.
- Included active and inactive students.
- Added different course credit values.
- Used different enrollment statuses.
- Verified records and relationships through Django Admin.

### Week 1 Screenshots

**Login Page**

![Login Page](docs/screenshots/login_page_ss.png)

**Dashboard**

![Dashboard](docs/screenshots/Dashboard_ss.png)

**Department**

![Department](docs/screenshots/Department_ss.png)

**Students**

![Students](docs/screenshots/Student_ss.png)

**Courses**

![Courses](docs/screenshots/courses_ss.png)

**Enrollments**

![Enrollments](docs/screenshots/Enroll_ss.png)

**Duplicate Enrollment Validation**

![Duplicate Enrollment](docs/screenshots/Duplicate_enrollment_ss.png)

**Department Deletion Protection**

![Department Deletion Error](docs/screenshots/Dept_delete_error_SS.png)

## 7. Week 2 Implementation

### 7.1 Django ORM Practice

Implemented 28 ORM practice functions covering basic, intermediate, and advanced queries.

Topics include:

- Retrieving and filtering records.
- Searching using field lookups.
- Ordering and limiting querysets.
- Aggregation using `Count`, `Avg`, `Min`, `Max`, and `Sum`.
- Annotation and grouping.
- Using `Q` objects and `F` expressions.
- Related model queries.
- `select_related()` and `prefetch_related()` optimization.

All 28 ORM questions are answered in `orm_practice.py`.

### Query Optimization Evidence

The following query counts were measured using the ORM practice script:

| Exercise | Without optimization | With optimization |
|---|---:|---:|
| A8 – select_related | 24 | 1 |
| A9 – prefetch_related | 49 | 3 |

Detailed query-count evidence is available in:

`docs/orm_shell_log.md`

### 7.2 Django Templates

- Configured project-level templates using `DIRS` and `APP_DIRS`.
- Created a reusable `base.html` template.
- Added reusable navbar, sidebar, footer, and form-field includes.
- Used template inheritance and reusable template tags.
- Integrated Tailwind CSS through its CDN.
- Created reusable page layouts for students, departments, and courses.

### 7.3 Frontend Pages

Implemented the following frontend pages:

- Student list with total count, search, department and status filters, and table.
- Student detail page.
- Department list with student and course counts.
- Course list with related department information.

The student list includes an empty state and clear-filters option.

### 7.4 Forms and Validation

Implemented three types of forms:

- Custom HTML department form with validation.
- Django `forms.Form` student search form.
- Django `ModelForm` for student creation and updating.

Form functionality includes:

- Required field validation.
- Duplicate department and email validation.
- Field-level error messages.
- Student information editing.
- Profile image upload through `request.FILES`.
- Multipart form encoding using `enctype="multipart/form-data"`.

### 7.5 Static and Media Files

Configured the following settings:

- `STATIC_URL`
- `STATICFILES_DIRS`
- `STATIC_ROOT`
- `MEDIA_URL`
- `MEDIA_ROOT`

Uploaded student profile images are stored under the media directory and served during development using Django's development media URL configuration.

### 7.6 WhiteNoise Configuration

Installed WhiteNoise and configured its middleware immediately after Django's `SecurityMiddleware`.

Configured static file storage using:

`whitenoise.storage.CompressedManifestStaticFilesStorage`

The static files directory is collected into `staticfiles/` using Django's `collectstatic` command.

#### WhiteNoise Verification

Commands and results:

**1. Django system check**

```bash
python manage.py check
```

Result: System check identified no issues.

**2. Collect static files**

```bash
python manage.py collectstatic --noinput
```

Result: Completed successfully. Static files were copied and post-processed. Two files were skipped due to conflicts.

**3. Static file verification with DEBUG=False**

Tested:

`/static/admin/css/base.css`

Result: HTTP 200 – CSS file served successfully.

**4. Missing media file verification**

Tested:

`/media/nonexistent.jpg`

Result: HTTP 404 – Missing media file returned the expected response.

`DEBUG=True` is retained for local development. WhiteNoise is configured to serve static files in production, while user-uploaded media requires separate media storage or web-server configuration in production.

### 7.7 Responsive Layout Testing

Tested the frontend at three viewport widths:

- 375px – Mobile
- 768px – Tablet
- 1280px – Desktop

### Week 2 Screenshots

#### Student Management Pages

**Student List**

![Student List](docs/screenshots/week2_student_list.png)

**Student Detail**

![Student Detail](docs/screenshots/week2_student_detail.png)

**Student Search and Filter**

![Student Search and Filter](docs/screenshots/week2_student_search_filter.png)

#### Department and Course Pages

**Department List**

![Department List](docs/screenshots/week2_department_list.png)

**Course List**

![Course List](docs/screenshots/week2_course_list.png)

#### Forms

**Department Form**

![Department Form](docs/screenshots/week2_department_form.png)

**Student Create Form**

![Student Create Form](docs/screenshots/week2_student_form.png)

**Student Edit Form**

![Student Edit Form](docs/screenshots/week2_student_edit_form.png)

#### Responsive Layout Testing

**375px – Mobile**

![375px](docs/screenshots/375_ss.png)

**768px – Tablet**

![768px](docs/screenshots/768_ss.png)

**1280px – Desktop**

![1280px](docs/screenshots/1280_ss.png)

## 8. Challenges and Solutions

### ORM Query Optimization
Used `select_related()` and `prefetch_related()` to reduce unnecessary database queries when retrieving related records.

### Related Model Queries
Practiced Django relationship lookups using foreign-key relationships and related field names.

### Form Validation
Implemented validation for required fields, duplicate values, email addresses, phone numbers, and future dates.

### Reusable Templates
Used template inheritance and includes to avoid repeating common frontend components.

### Static and Media Files
Configured Django static and media settings and verified static file delivery through WhiteNoise.

## 9. Verification

The following checks and functionality were tested during Week 2:

- ORM practice functions and query counts.
- Django system check.
- Static file collection.
- WhiteNoise static file delivery with `DEBUG=False`.
- Student list, detail, search, and filtering.
- Department and course pages.
- Department form validation.
- Student creation and updating.
- Profile image upload.
- Responsive layouts at 375px, 768px, and 1280px.


## 10. Week 3 – Class-Based Views

### 10.1 Student Class-Based Views

Converted all five student views from function-based views (FBVs) to Django generic class-based views (CBVs), as required by the assignment.

Implemented the following views:

- `StudentListView` (`ListView`) – Displays students with search, filtering, sorting, and pagination.
- `StudentDetailView` (`DetailView`) – Displays student details and related enrollments.
- `StudentCreateView` (`CreateView`) – Handles student creation using `StudentForm` and `SuccessMessageMixin`.
- `StudentUpdateView` (`UpdateView`) – Handles student updates using `StudentForm`, displays a success message, and redirects to the student's detail page.
- `StudentDeleteView` (`DeleteView`) – Handles student deletion with a confirmation page and success message.

Updated `students/urls.py` to use the class-based views through `.as_view()`.

### 10.2 Search, Filtering, and Sorting

Preserved the student list functionality during the conversion to class-based views.

Implemented:

- Search by student name, email, and roll number.
- Filtering by department.
- Filtering by active and inactive student status.
- Sorting by name (A–Z and Z–A), newest, oldest, and roll number.
- Case-insensitive alphabetical sorting by student name.

Verified the sorting functionality through the browser.

### 10.3 Pagination

Configured `StudentListView` with `paginate_by = 10`.

Verified pagination using the existing 23 student records.

| Page | Students displayed | Result range |
|---|---:|---|
| Page 1 | 10 | 1–10 |
| Page 2 | 10 | 11–20 |
| Page 3 | 3 | 21–23 |

Verified page navigation using page numbers, Next, and Previous links.

**Invalid Page Number Handling**

The original function-based student list from Task 3 used Django's `get_page()` method, which handles invalid page numbers gracefully.

The class-based `ListView` uses Django's built-in pagination, which returns HTTP 404 for invalid page requests.

The following cases were tested:

- `?page=999` – HTTP 404 because the requested page contains no results.
- `?page=abc` – HTTP 404 because the page value cannot be converted to an integer.

This is the expected behaviour of Django's built-in `ListView` pagination.

### 10.4 Browser Verification

Verified the following functionality through the student management frontend:

- Student listing and total student count.
- Student detail page.
- Student creation.
- Student information updating.
- Student deletion with confirmation.
- Search and filtering.
- Sorting options.
- Pagination with 10 students per page.
- Navigation between all three pages.
- Invalid pagination handling.

### 10.5 Django System Check

Executed the following command:

```bash
python manage.py check
```

Result: System check identified no issues.

### 10.6 Automated Test Status

Executed:

```bash
python manage.py test students
```

Result: `Found 0 test(s)` because no automated tests were defined in `students/tests.py`.

Browser verification was performed separately to check the functionality of the converted class-based views.

### 11. Week 3 – Final UI Improvements

Implemented a responsive Student Management System dashboard using Django template inheritance and Tailwind CSS.

Dashboard features include:
- Five statistic cards showing student, department, course, and enrollment counts.
- Recent student registrations and recent enrollments.
- Responsive navbar and sidebar navigation.
- Search, filtering, and pagination across data pages.
- Consistent styling, status badges, and empty states.

#### Week 3 Dashboard Screenshots

**Desktop View**

![Week 3 Dashboard Desktop](docs/screenshots/week_3_dashboard_desktop_view.png)

**Mobile View**

![Week 3 Dashboard Mobile](docs/screenshots/week_3_dashboard_mobile_view.png)
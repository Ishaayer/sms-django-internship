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

### Student Class-Based Views

Converted the five student views to Django generic class-based views:

- `StudentListView` – Student listing, search, filtering, sorting, and pagination.
- `StudentDetailView` – Student details and related enrollments.
- `StudentCreateView` – Student creation.
- `StudentUpdateView` – Student information updating.
- `StudentDeleteView` – Student deletion with confirmation.

### Pagination Behaviour

The original function-based student list used Django's `get_page()` method, which handles invalid page numbers gracefully.

The class-based `ListView` uses Django's built-in pagination. Invalid page numbers, such as `?page=999` or `?page=abc`, return HTTP 404.

This difference is expected Django behaviour.
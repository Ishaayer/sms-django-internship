# Student Management System

## 1. Project Description

The Student Management System is a Django-based web application developed during the Django Internship Program.

It manages students, departments, courses, and enrollments through Django Admin and custom frontend pages.

The project demonstrates Django models and database relationships, ORM queries, reusable templates, responsive layouts, CRUD operations, search and filtering, form validation, profile image uploads, class-based views, pagination, and static file configuration using WhiteNoise.

## 2. Features

- Dashboard with statistics and recent student registrations and enrollments.
- Student, department, course, and enrollment management.
- Create, view, update, and delete operations.
- Student search by name, email, and roll number.
- Filtering by department and student status.
- Sorting records using different options.
- Pagination for data listing pages.
- Form validation and user-friendly error messages.
- Student profile image uploads.
- Responsive frontend for mobile, tablet, and desktop.
- Customized Django Admin interface using Jazzmin.
- Django ORM practice and query optimization.
- Static file handling using WhiteNoise.

## 3. Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Django 6.1.3 | Backend web framework |
| SQLite | Database |
| Django Jazzmin 3.0.5 | Customized admin interface |
| HTML | Page structure |
| Tailwind CSS | Frontend styling |
| JavaScript | Frontend interactions |
| WhiteNoise 6.12.0 | Static file serving |
| Pillow 13.0.0 | Image processing |
| python-dotenv 1.2.4 | Environment variable management |
| Git and GitHub | Version control and source code hosting |

Dependency versions are recorded in `requirements.txt`.

## 4. Setup Instructions

### 4.1 Clone the Repository

```bash
git clone https://github.com/Ishaayer/sms-django-internship.git
cd sms-django-internship
```

### 4.2 Create a Virtual Environment

```bash
python -m venv venv
```

### 4.3 Activate the Virtual Environment

**Windows:**

```cmd
venv\Scripts\activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### 4.4 Install Dependencies

```bash
pip install -r requirements.txt
```

### 4.5 Configure Environment Variables

Create a local `.env` file from the provided example.

**Windows:**

```cmd
copy .env.example .env
```

**Linux/macOS:**

```bash
cp .env.example .env
```

Open `.env` and replace the placeholder secret key with your own Django secret key.

Example:

```env
SECRET_KEY=your-own-secret-key
DEBUG=True
```

Do not commit your actual `.env` file or secret key to GitHub.

### 4.6 Apply Database Migrations

```bash
python manage.py migrate
```

### 4.7 Create a Superuser

```bash
python manage.py createsuperuser
```

Follow the prompts to create an administrator account.

### 4.8 Run the Development Server

```bash
python manage.py runserver
```

Open the application:

- Frontend: http://127.0.0.1:8000/
- Django Admin: http://127.0.0.1:8000/admin/

## 5. Project Structure

```text
sms-django-internship/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── views.py
│   ├── asgi.py
│   └── wsgi.py
│
├── students/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   └── urls.py
│
├── departments/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── courses/
│   ├── migrations/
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
│   ├── orm_shell_log.md
│   └── TESTING.md
│
├── orm_practice.py
├── manage.py
├── requirements.txt
├── .env.example
└── README.md
```

Local environment files, the virtual environment, the SQLite database, uploaded media, and collected static files are excluded from Git.

## 6. Model Overview

### Department

Stores department information. A department can have multiple students and courses.

### Student

Stores student information and connects each student to a department.

### Course

Stores course information and connects each course to a department.

### Enrollment

Connects students and courses and stores enrollment details, including enrollment status.

### Model Relationships

- One department can have multiple students.
- One department can offer multiple courses.
- One student can have multiple enrollments.
- One course can have multiple enrollments.
- Enrollment connects students and courses through their respective foreign-key relationships.

## 7. Week 1 Implementation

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

## 8. Week 2 Implementation

### 8.1 Django ORM Practice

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

Detailed query-count evidence is available in `docs/orm_shell_log.md`.

### 8.2 Django Templates

- Configured project-level templates using `DIRS` and `APP_DIRS`.
- Created a reusable `base.html` template.
- Added reusable navbar, sidebar, footer, and form-field includes.
- Used template inheritance and reusable template tags.
- Integrated Tailwind CSS through its CDN.
- Created reusable page layouts for students, departments, and courses.

### 8.3 Frontend Pages

Implemented the following frontend pages:

- Student list with total count, search, department and status filters, and table.
- Student detail page.
- Department list with student and course counts.
- Course list with related department information.

The student list includes an empty state and clear-filters option.

### 8.4 Forms and Validation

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

### 8.5 Static and Media Files

Configured the following settings:

- `STATIC_URL`
- `STATICFILES_DIRS`
- `STATIC_ROOT`
- `MEDIA_URL`
- `MEDIA_ROOT`

Uploaded student profile images are stored under the media directory and served during development using Django's development media URL configuration.

### 8.6 WhiteNoise Configuration

Installed WhiteNoise and configured its middleware immediately after Django's `SecurityMiddleware`.

Configured static file storage using:

`whitenoise.storage.CompressedManifestStaticFilesStorage`

Static files are collected into `staticfiles/` using Django's `collectstatic` command.

#### WhiteNoise Verification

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

### 8.7 Responsive Layout Testing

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

## 9. Week 3 Implementation

### 9.1 CRUD Operations

Implemented create, read, update, and delete operations for:

- Students
- Departments
- Courses
- Enrollments

Added form validation, success messages, appropriate redirects, and delete confirmation pages.

### 9.2 Search, Filtering, and Sorting

Implemented search and filtering functionality for the student and course listing pages.

Student listing supports:

- Search by student name, email, and roll number.
- Filtering by department.
- Filtering by active and inactive status.
- Sorting by name (A–Z and Z–A), newest, oldest, and roll number.
- Case-insensitive alphabetical sorting by student name.

Course listing supports:

- Search by course information.
- Filtering by department.
- Sorting options, including course popularity.

Search and filter parameters are preserved when navigating the listing pages.

### 9.3 Pagination

Implemented pagination with 10 records per page.

The student listing uses Django's generic `ListView` pagination.

Verified student pagination using 23 student records:

| Page | Students displayed | Result range |
|---|---:|---|
| Page 1 | 10 | 1–10 |
| Page 2 | 10 | 11–20 |
| Page 3 | 3 | 21–23 |

Course listing pagination was also tested.

### 9.4 Student Class-Based Views

Converted all five student views from function-based views (FBVs) to Django generic class-based views (CBVs), as required by the assignment.

Implemented:

- `StudentListView` (`ListView`) – Displays students with search, filtering, sorting, and pagination.
- `StudentDetailView` (`DetailView`) – Displays student details and related enrollments.
- `StudentCreateView` (`CreateView`) – Handles student creation using `StudentForm` and `SuccessMessageMixin`.
- `StudentUpdateView` (`UpdateView`) – Handles student updates using `StudentForm`, displays a success message, and redirects to the student's detail page.
- `StudentDeleteView` (`DeleteView`) – Handles student deletion with a confirmation page and success message.

Updated `students/urls.py` to use the class-based views through `.as_view()`.

The other application views retain their function-based implementations.

### 9.5 Invalid Pagination Handling

The original function-based student list from Task 3 used Django's `get_page()` method, which handles invalid page numbers gracefully.

The class-based `ListView` uses Django's built-in pagination, which returns HTTP 404 for invalid page requests.

Tested:

- `?page=999` – HTTP 404 because the requested page contains no results.
- `?page=abc` – HTTP 404 because the page value cannot be converted to an integer.

The course function-based view handles invalid page values by loading the listing page rather than producing a server error.

### 9.6 Responsive Dashboard and UI Improvements

Implemented a responsive Student Management System dashboard using Django template inheritance and Tailwind CSS.

Dashboard features include:

- Five statistic cards showing student, department, course, and enrollment counts.
- Recent student registrations and recent enrollments.
- Responsive navbar and sidebar navigation.
- Search, filtering, and pagination across data pages.
- Consistent styling, status badges, and empty states.

### 9.7 Browser Verification

Verified the following functionality through the frontend:

- Student listing and total student count.
- Student detail page.
- Student creation and updating.
- Student deletion with confirmation.
- Department, course, and enrollment CRUD operations.
- Search and filtering.
- Sorting options.
- Pagination and page navigation.
- Invalid pagination handling.
- Navigation between application pages.

### 9.8 Django System Check

Executed:

```bash
python manage.py check
```

Result: System check identified no issues.

Also checked migration consistency:

```bash
python manage.py makemigrations --check --dry-run
```

Result: No changes detected.

### 9.9 Automated Test Status

Executed:

```bash
python manage.py test
```

No automated test cases were defined in the project. Manual browser testing was performed separately and documented in `docs/TESTING.md`.

### Week 3 Dashboard Screenshots

**Desktop View**

![Week 3 Dashboard Desktop](docs/screenshots/week_3_dashboard_desktop_view.png)

**Mobile View**

![Week 3 Dashboard Mobile](docs/screenshots/week_3_dashboard_mobile_view.png)

## 10. Challenges, Solutions, and Learning Outcomes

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

### Function-Based and Class-Based Views

Learned to convert function-based views into Django generic class-based views while preserving existing application functionality.

### Search, Filtering, and Pagination

Implemented combined search and filtering, sorting, and pagination while preserving query parameters.

### Responsive UI

Improved frontend usability across mobile, tablet, and desktop screen sizes.

## 11. Testing and Verification

The application was tested through manual browser testing and Django management commands.

The final testing report covers:

1. URL and navigation verification.
2. CRUD operations.
3. Foreign-key relationship behaviour.
4. Form validation.
5. Profile image uploads.
6. Static file collection and delivery.
7. Invalid pagination handling.
8. Search and filter combinations.
9. Delete confirmation.
10. Browser console and server error checks.

See [Final Testing Report](docs/TESTING.md) for the complete testing checklist, results, and notes.

Additional ORM optimization evidence is available in [ORM Shell Log](docs/orm_shell_log.md).

## 12. Known Notes

- Tailwind CSS is integrated through its CDN. Its production-use warning does not affect local functionality.
- Uploaded media is served through Django's development server when `DEBUG=True`. Production deployment requires separate media storage or web-server configuration.
- No automated test cases are currently defined; functionality was verified through manual testing.
- The project uses the Django version pinned in `requirements.txt`. Check that file when setting up the development environment.

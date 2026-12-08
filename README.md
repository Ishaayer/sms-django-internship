# Week-1 ReadMe:

# Student Management System

## 1. Project Description

The Student Management System is a Django-based web application developed to manage students, departments, courses, and enrollments through the Django Admin interface.

## 2. Tech Stack

- Python
- Django
- SQLite
- Django Jazzmin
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

Open [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/) in your browser.

## 4. Project Structure

The Django project is organized into different files and folders, with each having its own purpose. This makes the project easier to understand, manage, and work on.

- config/ – This is the main project folder where all the important configuration files are stored.

- settings.py – I use this file to manage the main settings of my project, such as database configuration, installed apps, and other settings.

- urls.py – This file handles the website URLs and decides which page or view should be opened when someone visits a particular URL.

- asgi.py – This file helps the project run using ASGI servers and is mainly useful for handling asynchronous features.

- wsgi.py – This file helps connect the Django project with web servers when deploying the application.

- init.py – This file tells Python that the project folder is a package so that its files can be imported when needed.

- manage.py – I use this file to perform different Django tasks, such as running the server, creating apps, and managing database migrations.

## 5. Model Overview

### Department

Stores department information. A department can have multiple students and courses.

### Student

Stores student information and connects each student to a department.

### Course

Stores course information and connects each course to a department.

### Enrollment

Connects students and courses and stores enrollment details, including enrollment status.

## 6. Task 6 Notes

- Customized the Django Admin interface using Jazzmin.
- Updated the admin theme, navbar, sidebar, and branding.
- Added sample departments, students, courses, and enrollments.
- Added student profile images.
- Included active and inactive students.
- Added different course credit values.
- Used different enrollment statuses.
- Verified the records and relationships through Django Admin.



#Week-2 README:


## Responsive Layout Testing

### 375px
![375px](C:\Users\A S U S\OneDrive\Desktop\sms_project\docs\screenshot_week2\375_ss.png)

### 768px
![768px](C:\Users\A S U S\OneDrive\Desktop\sms_project\docs\screenshot_week2\768_ss.png)

### 1280px
![1280px](C:\Users\A S U S\OneDrive\Desktop\sms_project\docs\screenshot_week2\1280_ss.png)

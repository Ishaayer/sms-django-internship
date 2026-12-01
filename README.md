Project Structure:
The Django project is organized into different files and folders, with each having its own purpose. This makes the project easier to understand, manage, and work on.
- sms_project/ – This is the main project folder where all the important configuration files are stored.
- settings.py – I use this file to manage the main settings of my project, such as database configuration, installed apps, and other settings.
- urls.py – This file handles the website URLs and decides which page or view should be opened when someone visits a particular URL.
- asgi.py – This file helps the project run using ASGI servers and is mainly useful for handling asynchronous features.
- wsgi.py – This file helps connect the Django project with web servers when deploying the application.
- init.py – This file tells Python that the project folder is a package so that its files can be imported when needed.
- manage.py – I use this file to perform different Django tasks, such as running the server, creating apps, and managing database migrations.
- students/ – This folder contains the main features of my Student Management System, including adding, viewing, updating, and deleting student information.
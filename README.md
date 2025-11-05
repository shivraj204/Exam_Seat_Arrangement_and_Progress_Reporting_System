# Exam_Seat_Arrangement_and_Progress_Reporting_System


Setup and Run Create database in MySQL: CREATE DATABASE exam_db;
Run migrations: python manage.py makemigrations && python manage.py migrate
Create superuser: python manage.py createsuperuser
Populate data via admin or fixtures.
Run server: python manage.py runserver
Access: /allocate/ to allocate, /list/ to view, /report/<id>/ for reports.

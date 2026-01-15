# Django-User-Authentication

# Django API Authentication Project

## Overview
This is a Django-based API project that implements user authentication and provides a custom management command for bulk user creation. The project is designed for learning, testing, and evaluation purposes.

---

## Requirements
- Python 3.x  
- Django  
- Virtual Environment (recommended)

---

## Project Setup & Execution

### Database Migration
Run the following commands to initialize the database:
```bash
python manage.py makemigrations
python manage.py migrate


python manage.py createsuperuser


Username: admin
Email: admingmail.com
Password: admin123


http://127.0.0.1:8000/admin/

python manage.py bulk_users
python manage.py runserver ///for run

http://127.0.0.1:8000/

# Student Grades API

A Django REST Framework API for managing student grade records with full CRUD operations, serialization, and token-based authentication.

## Overview
RESTful API backend for a student grade management system. Built with Django REST Framework (DRF), exposing endpoints for creating, retrieving, updating, and deleting student grade records.

## Features
- Student grade CRUD REST endpoints
- Django REST Framework serializers
- Model-based data validation
- Django admin for data management
- SQLite database with ORM migrations

## Technologies Used
- **Framework:** Django + Django REST Framework
- **Database:** SQLite (Django ORM)
- **Language:** Python 3
- **API Style:** REST

## Project Structure
```
api/
+-- models.py           # Student and Grade data models
+-- serializers.py      # DRF serializers for JSON conversion
+-- views.py            # API view functions / viewsets
+-- urls.py             # API URL routing
+-- admin.py            # Admin registration
+-- migrations/         # Database schema migrations

studentgrades/
+-- settings.py
+-- urls.py
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/grades/ | List all grades |
| POST | /api/grades/ | Create a grade record |
| GET | /api/grades/:id/ | Get grade by ID |
| PUT | /api/grades/:id/ | Update grade record |
| DELETE | /api/grades/:id/ | Delete grade record |

## Getting Started
```bash
pip install django djangorestframework
python manage.py migrate
python manage.py runserver
```

API available at: http://localhost:8000/api/grades/

## Author
Kandy Kochar

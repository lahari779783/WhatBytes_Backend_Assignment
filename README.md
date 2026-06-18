# Healthcare Backend API

A Django REST Framework-based Healthcare Backend developed as part of the **WhatBytes Backend Developer Internship Assignment**. The project provides secure JWT authentication along with APIs to manage patients, doctors, and patient-doctor mappings using PostgreSQL.

---

# Features

* User Registration
* User Login with JWT Authentication
* Patient Management (CRUD)
* Doctor Management (CRUD)
* Patient-Doctor Mapping
* PostgreSQL Database Integration
* Django ORM for Data Modeling
* RESTful API Design
* Environment Variable Configuration
* Authentication & Permission Protected Endpoints

---

# Tech Stack

* Python 3.x
* Django
* Django REST Framework
* PostgreSQL
* djangorestframework-simplejwt
* python-decouple

---

# Project Structure

```
healthcare_backend/
│
├── accounts/
├── patients/
├── doctors/
├── mappings/
├── config/
├── manage.py
├── requirements.txt
├── .env
└── README.md
```

---

# Setup Instructions

## 1. Clone the repository

```bash
git clone <repository-url>
cd healthcare_backend
```

## 2. Create virtual environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux/macOS

```bash
source venv/bin/activate
```

---

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure environment variables

Create a `.env` file in the project root.

```env
SECRET_KEY=your-secret-key

DEBUG=True

DB_NAME=healthcare_db
DB_USER=postgres
DB_PASSWORD=your_postgres_password
DB_HOST=localhost
DB_PORT=5432
```

---

## 5. Apply migrations

```bash
python manage.py makemigrations

python manage.py migrate
```

---

## 6. Run the server

```bash
python manage.py runserver
```

Server will start at:

```
http://127.0.0.1:8000/
```

---

# Authentication APIs

## Register User

**POST**

```
/api/auth/register/
```

Request

```json
{
    "username": "lahari",
    "email": "lahari@example.com",
    "password": "password123"
}
```

---

## Login User

**POST**

```
/api/auth/login/
```

Request

```json
{
    "username": "lahari",
    "password": "password123"
}
```

Response

```json
{
    "refresh": "<refresh_token>",
    "access": "<access_token>"
}
```

Use the Access Token for authenticated endpoints.

---

# Patient APIs

| Method | Endpoint              | Description       |
| ------ | --------------------- | ----------------- |
| POST   | `/api/patients/`      | Create Patient    |
| GET    | `/api/patients/`      | Get All Patients  |
| GET    | `/api/patients/<id>/` | Get Patient by ID |
| PUT    | `/api/patients/<id>/` | Update Patient    |
| DELETE | `/api/patients/<id>/` | Delete Patient    |

---

# Doctor APIs

| Method | Endpoint             | Description      |
| ------ | -------------------- | ---------------- |
| POST   | `/api/doctors/`      | Create Doctor    |
| GET    | `/api/doctors/`      | Get All Doctors  |
| GET    | `/api/doctors/<id>/` | Get Doctor by ID |
| PUT    | `/api/doctors/<id>/` | Update Doctor    |
| DELETE | `/api/doctors/<id>/` | Delete Doctor    |

---

# Patient-Doctor Mapping APIs

| Method | Endpoint                      | Description              |
| ------ | ----------------------------- | ------------------------ |
| POST   | `/api/mappings/`              | Assign Doctor to Patient |
| GET    | `/api/mappings/`              | Get All Mappings         |
| GET    | `/api/mappings/<patient_id>/` | Get Doctors for Patient  |
| DELETE | `/api/mappings/delete/<id>/`  | Remove Mapping           |

---

# Authentication

Protected endpoints require JWT authentication.

Add the following header:

```
Authorization: Bearer <access_token>
```

---

# Database

The project uses **PostgreSQL** as the backend database.

Database interactions are implemented using **Django ORM**.

---

# Validation & Security

* JWT-based Authentication
* Password Hashing
* Authenticated CRUD Operations
* Environment Variables for Sensitive Configuration
* Duplicate Mapping Prevention
* Input Validation using Django REST Framework Serializers

---

# Testing

The APIs can be tested using:

* Postman
* Insomnia
* Thunder Client

---

# Author

**Lahari M**

Backend & AI Developer

GitHub: https://github.com/lahari779783

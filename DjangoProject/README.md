# Loginify - Django User Authentication and CRUD API

Loginify is a Django-based web application combined with a REST API that provides a complete user management system. It features a modern, glassmorphic User Interface for user signups, logins, and session management, as well as a robust CRUD API built with Django REST Framework (DRF) to manage user profiles.

---

## Table of Contents
1. [Project Overview](#project-overview)
2. [Technology Stack](#technology-stack)
3. [Loginify Web Application](#loginify-web-application)
4. [User CRUD REST API](#user-crud-rest-api)
5. [Django ORM Shell Operations](#django-orm-shell-operations)
6. [Getting Started](#getting-started)

---

## Project Overview

This project implements a complete user details storage system (`UserDetails`) with a dual interface:
- **Web UI Application (`Loginify`)**: A beautifully styled dark-themed interface built using HTML, CSS (with responsive grid/flexbox layouts), and Django templates.
- **REST API Subsystem**: A set of endpoints enabling external applications to create, read, update, and delete (CRUD) user profiles, fully integrated with a Postman collection for validation.

---

## Technology Stack

- **Backend**: Python 3.14+, Django 6.0+
- **REST Framework**: Django REST Framework (DRF)
- **Database**: SQLite3 (using Django ORM)
- **Frontend**: Custom HTML5, CSS3 (featuring glassmorphism, responsive inputs, and interactive CSS notifications)
- **API Testing**: Postman

---

## Loginify Web Application

The `Loginify` application manages signup, login, session validation, and account viewing using a modern dark UI with gradient backgrounds.

### 0. Hello World & URL Configuration Verification
- **Paths**: `/` (root) and `/api/account/hello/`
- **Description**: Verifies URL routing and basic view responses. The root path displays a Django 404 page indicating the active URL configuration patterns, and the hello endpoint returns a simple text string.
- **Screenshots**:
  ![Django Root 404 Page](Screenshots/Task3_Django_p1.png)
  ![Django Hello World Page](Screenshots/Task3_Django_P2.png)

### 1. Signup / Registration Page
- **Path**: `/api/account/signup/`
- **Description**: Allows new users to create accounts using a unique username, email address, and a secure password.
- **Screenshot**:
  ![Loginify Signup Page](Screenshots/Task3_Django_P3.png)

### 2. Registration Confirmation
- **Path**: `/api/account/confirmation/`
- **Description**: Displays a success confirmation card once registration completes, redirecting the user to login.
- **Screenshot**:
  ![Loginify Signup Confirmed](Screenshots/Task3_Django_P4.png)

### 3. Login Page
- **Path**: `/api/account/login/`
- **Description**: Allows users to enter their credentials to establish a secure, session-backed login.
- **Screenshot**:
  ![Loginify Login Page](Screenshots/Task3_Django_P6.png)

### 4. User Dashboard / Success Page
- **Path**: `/api/account/success/`
- **Description**: Shows the user's details and active session status once successfully authenticated, with an option to Sign Out.
- **Screenshot**:
  ![Loginify Dashboard Page](Screenshots/Task3_Django_P5.png)

### 5. Django Admin Portal
- **Path**: `/admin/`
- **Description**: Provides administrative actions to manage `UserDetails` records in dark mode.
- **Screenshot**:
  ![Django Admin Panel](Screenshots/Task3_Django_P7.png)

---

## User CRUD REST API

The application exposes a set of endpoints under `/api/users/` for standard CRUD actions, serialized through Django REST Framework. A Postman collection (`User CRUD API.postman_collection.json`) is included in the project root.

### 1. Get All Users
* **Endpoint**: `GET /api/users/`
* **Description**: Returns a list of all registered users.
* **Screenshot**:
  ![Postman - Get All Users](Screenshots/Task5_GetAllUser.png)

### 2. Search/Get a Single User
* **Endpoint**: `GET /api/users/get/?email=<email>&name=<username>`
* **Description**: Retrieves details for a specific user using query parameters.
* **Screenshot**:
  ![Postman - Search User](Screenshots/Task5_SearchUser.png)

### 3. Update User Details
* **Endpoint**: `POST /api/users/update/`
* **Description**: Modifies the email, username, or password of an existing user.
* **Screenshot**:
  ![Postman - Update User](Screenshots/Task5_UpdateUser.png)

### 4. Delete User
* **Endpoint**: `POST /api/users/delete/`
* **Description**: Removes a user from the system by email.
* **Screenshot**:
  ![Postman - Delete User](Screenshots/Task5_DeleteUser.png)

---

## Django ORM Shell Operations

You can interact with the database directly using the Django ORM shell. The screenshots illustrate common commands:

### Query and Delete Records (Part 1)
- Using Django shell (`python manage.py shell`) to query all user objects and delete a specific user.
- **Screenshot**:
  ![Django ORM Shell Query & Delete](Screenshots/Task4_Django_Part1.png)

### Create and Filter Records (Part 2)
- Using `UserDetails.objects.create(...)` and `UserDetails.objects.filter(...)` to query instances.
- **Screenshot**:
  ![Django ORM Shell Create & Filter](Screenshots/Task4_Django_Part2.png)

### Update and Delete Records (Part 3)
- Using `.update(...)` and `.delete()` to alter user data directly via Django shell.
- **Screenshot**:
  ![Django ORM Shell Update & Delete](Screenshots/Task4_Django_Part3.png)

---

## Getting Started

### 1. Installation
Clone the repository and set up a virtual environment:
```bash
python -m venv DjangoAssignment
source DjangoAssignment/bin/activate  # On macOS/Linux
# or DjangoAssignment\Scripts\activate on Windows
```

### 2. Install Dependencies
Ensure you have Django and Django REST Framework installed:
```bash
pip install django djangorestframework
```

### 3. Run Migrations
```bash
python login_system/manage.py migrate
```

### 4. Run the Server
```bash
python login_system/manage.py runserver
```
The server will start at `http://127.0.0.1:8000/`. You can access the UI at `http://127.0.0.1:8000/api/account/` and the API at `http://127.0.0.1:8000/api/users/`.

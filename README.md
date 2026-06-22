# Intern Management Portal

## Project Overview

The **Intern Management Portal** is a Flask-based web application developed as part of the TESRECO Technologies internship assessment.

The application manages interns, mentors, attendance records, and performance-related information using Flask and SQLite.

---

## Technologies Used

* Python
* Flask
* SQLite
* HTML
* CSS
* Jinja2
* Postman

---

## Project Features

### Advanced Python

* Intern Class
* Decorators
* Custom Iterator
* Generator Functions
* Custom Exceptions
* Shallow Copy vs Deep Copy
* Multiple Inheritance
* Abstract Classes
* Functional Programming
* CSV File Handling
* Multithreading
* Multiprocessing
* Logging
* SQLite CRUD Operations

### Flask

* Home Page
* About Page
* Register Intern API
* View Intern API
* Update Intern API
* Delete Intern API
* Attendance Module
* Mentor Assignment Module
* CRUD Web Application

---

## Installation

Clone the repository

```bash
git clone <repository-url>
```

Move into the project

```bash
cd Intern-Management-Portal
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

---

## API Endpoints

| Method | Endpoint       | Description     |
| ------ | -------------- | --------------- |
| POST   | /register      | Register Intern |
| GET    | /interns       | View Interns    |
| PUT    | /intern/<id>   | Update Intern   |
| DELETE | /intern/<id>   | Delete Intern   |
| POST   | /attendance    | Mark Attendance |
| POST   | /assign-mentor | Assign Mentor   |

---

## Database

SQLite Database

```
interns.db
```

---

## Author

Nidhi Agrawal

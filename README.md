# CampusHub ERP

## Project Description
CampusHub ERP is a Python-based college management system.
It manages students, faculty, courses and enrollments using
object-oriented programming, SQLite, SQLAlchemy and Flask REST APIs.

## Features
- Student, Faculty and Course management
- Student enrollment management
- Multithreading and multiprocessing
- Asynchronous data loading using asyncio
- JSON data export and import
- Regular expression validation
- SQLite database using SQLAlchemy ORM
- REST API using Flask
- Unit testing using pytest
- Logging and error handling
- Singleton Design Pattern
- Factory Method Design Pattern
- Repository Pattern

## Technologies Used
- Python
- Flask
- SQLAlchemy
- SQLite
- JSON
- Pytest

## How to Run

Install dependencies:

    pip install -r requirements.txt

Run the main application:

    python -m app.main

Run the REST API:

    python -m api.app

Open in browser:

    http://127.0.0.1:5000

## Run Tests

    python -m pytest test -v

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /students | View students |
| POST | /students | Add student |
| PUT | /students/ST001 | Update student |
| DELETE | /students/ST001 | Delete student |
| GET | /faculty | View faculty |
| GET | /courses | View courses |
| GET | /enrollments | View enrollments |
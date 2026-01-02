# Project Overview: FitTrack Pro

## Introduction
FitTrack Pro is a comprehensive Gym Management System designed to streamline the daily operations of a fitness center. It provides a unified interface for managing staff, members, equipment, classes, and financial records. The project is built with a focus on data integrity, security, and user experience.

## Technical Stack
The project utilizes a modern, robust technology stack:
- **Language:** Python 3.10+
- **User Interface:** Flet (Flutter for Python) - Allows building real-time web, mobile, and desktop apps in Python.
- **Database:** PostgreSQL - An advanced, open-source relational database.
- **Database Adapter:** `psycopg2-binary` - For Python-PostgreSQL connectivity.
- **Visualization:** `flet.charts` and Lottie animations for analytics.

## Architecture: Model-View-Controller (MVC)
The application follows the strict MVC design pattern to ensure separation of concerns:

1.  **Models (`models/`)**: Handle all data logic and database interactions. They execute SQL queries and return raw data.
2.  **Views (`views/`)**: Handle the User Interface. They display data to the user and capture inputs. They never communicate directly with the database.
3.  **Controllers (`controllers/`)**: Act as the bridge. They receive user input from Views, process business logic, call Models to fetch/save data, and update Views.

## Project Structure
```
DB project/
├── config.py           # Database configuration and credentials
├── database.py         # Database connection wrapper
├── init_db.py          # Database initialization script (Schema & Seed data)
├── main.py             # Application entry point
├── controllers/        # Business logic layer
├── models/             # Data access layer
├── views/              # UI presentation layer
├── sql/                # Raw SQL queries, procedures, and views
│   ├── analytics/      # Complex analytical queries
│   ├── procedures_and_views.sql
│   └── [entity]/       # CRUD SQL files for each entity
└── documentation/      # Project documentation
```

## Key Features
- **Dashboard:** Real-time analytics (Revenue, Peak Hours, Popular Classes).
- **Member Management:** Registration, Plans, and Status tracking.
- **Staff Management:** Role-based access and administration.
- **Operations:** Class scheduling, Attendance tracking, and Equipment maintenance.
- **Security:** Role-Based Access Control (RBAC) at the database level.

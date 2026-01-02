# FitTrack Pro - Gym Management System

## 1. Project Overview
**FitTrack Pro** is a full-stack desktop application designed for comprehensive gym management. It leverages a **Python (Flet)** frontend and a **PostgreSQL** backend to provide a secure, scalable, and user-friendly solution for managing members, staff, finances, and gym operations.

---

## 2. Database Architecture (Deep Dive)

The database is designed with strict adherence to **Relational Database** principles, ensuring data integrity through normalization, foreign keys, and constraints.

### A. Core Tables & Relationships

1.  **`Branch`** (The Root Entity)
    *   **Purpose:** Represents physical gym locations.
    *   **Columns:** `branch_id` (PK), `name` (Unique), `city`, `address`, `operating_hours`.
    *   **Relationships:** Parent to `Staff`, `Member`, `Equipment`, `Class`.

2.  **`Staff`** (Workforce)
    *   **Purpose:** Manages employees and system access.
    *   **Columns:** `staff_id` (PK), `branch_id` (FK), `role` (Manager/Trainer), `email` (Unique), `password_hash` (SHA-256).
    *   **Security:** Passwords are never stored in plain text.
    *   **Constraint:** `ON DELETE CASCADE` -> If a Branch closes, its Staff are removed.

3.  **`MembershipPlan`** (Product Catalog)
    *   **Purpose:** Defines subscription tiers (e.g., "Gold - 12 Months").
    *   **Columns:** `plan_id` (PK), `fee`, `duration_months`.
    *   **Constraint:** `CHECK (fee >= 0)` ensures no negative pricing.


    *   **Columns:** `member_id` (PK), `branch_id` (FK), `membership_plan_id` (FK), `status` (Active/Inactive).
    *   **Design Choice:** `ON DELETE SET NULL` on Plan -> If a Plan is discontinued, the Member record remains but with no active plan link.
5.  **`Subscription`** (Billing Cycle)
    *   **Purpose:** Links a Member to a Plan for a specific time range.
    *   **Columns:** `subscription_id` (PK), `start_date`, `end_date`, `auto_renewal`.
    *   **Logic:** Separated from `Member` to allow a history of past subscriptions.
6.  **`Class` & `Attendance`** (Operations)
    *   **`Class`:** Scheduled sessions (Yoga, HIIT) linked to a `Trainer` (Staff).
    *   **`Attendance`:** A many-to-many link between `Member` and `Class`.
        *   Includes `checkin_time` (Timestamp) and `performance_rating`.

#### 1. Views (Virtual Tables)

#### 2. Stored Procedures (Atomic Transactions)
We use Procedures to handle critical data insertions safely.
*   **`sp_add_member`**: Encapsulates the creation of a member, ensuring all required fields are present before the commit.
*   **`sp_add_staff`**: Handles the secure insertion of staff credentials.

#### 3. Security (Role-Based Access Control)
To prevent catastrophic data loss (e.g., "DROP DATABASE"), the application **does not** run as the `postgres` superuser.
*   **Role:** `gym_app_user`
*   **Permissions:** `SELECT`, `INSERT`, `UPDATE`, `DELETE`.
*   **Restrictions:** Cannot `DROP` tables, `TRUNCATE` data, or modify the schema.

---

## 3. Application Flow

### Phase 1: Initialization (`init_db.py`)
1.  Connects as **Admin** (`postgres`).
2.  Executes `schema.sql` to build tables.
3.  Executes `procedures_and_views.sql`.
4.  Creates the restricted `gym_app_user`.
5.  Seeds the DB with a default Branch and Admin account.

### Phase 2: User Session (`main.py`)
2.  **Routing:** Checks route. Defaults to `/onboarding`.
3.  **Onboarding:** User views intro slides -> Clicks "Get Started" -> Navigates to `/login`.

### Phase 3: Authentication
1.  **Input:** User enters Email/Password.
2.  **Controller:** `AppController.login()` calls `StaffModel.authenticate()`.
3.  **Database:**
    *   Fetches `password_hash` for the email.
    *   Python hashes the input and compares.
4.  **Result:** If valid, user is redirected to `/dashboard`.

### Phase 4: Dashboard & Operations
1.  **Load:** `DashboardController` calls `AnalyticsModel`.
2.  **Query:** Model executes `SELECT * FROM v_branch_revenue` (and other views).
3.  **Render:** Flet draws the charts.
4.  **Interaction (e.g., Add Member):**
    *   User clicks "Add Member".
    *   Fills form -> Clicks Save.
    *   `MemberModel` calls `CALL sp_add_member(...)`.
    *   Database executes procedure -> Returns new ID.
    *   UI updates the Member List.

---

## 4. How to Run

1.  **Prerequisites:** PostgreSQL installed and running.

# FitTrack Pro - Gym Management System

## Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Database Design](#database-design)
- [Application Flow](#application-flow)
- [Installation & Setup](#installation--setup)
- [Usage](#usage)
- [Contributing](#contributing)
- [License](#license)

---

## Overview
FitTrack Pro is a comprehensive gym management system for multi-branch fitness centers. It streamlines operations, member management, staff administration, class scheduling, equipment maintenance, and provides real-time analytics for business insights.

## Features
- Real-time analytics dashboard (revenue, peak hours, popular classes)
- Member management (registration, plans, status tracking)
- Staff management (role-based access, administration)
- Class scheduling and attendance tracking
- Equipment inventory and maintenance logs
- Secure authentication and role-based access control
- Financial tracking (subscriptions, payments, auditing)

## Architecture
- **Frontend:** Python (Flet)
- **Backend:** PostgreSQL
- **Design Pattern:** Model-View-Controller (MVC)
- **Security:** Passwords are hashed (SHA-256), RBAC enforced

## Project Structure
```
DB project/
├── config.py           # Database configuration
├── database.py         # DB connection wrapper
├── init_db.py          # DB initialization script
├── main.py             # App entry point
├── controllers/        # Business logic
├── models/             # Data access layer
├── views/              # UI layer
├── sql/                # SQL queries, procedures, views
│   ├── analytics/      # Analytical queries
│   ├── procedures_and_views.sql
│   └── [entity]/       # CRUD SQL files
└── documentation/      # Project docs
```

## Database Design
### Core Tables & Relationships
- **Branch:** Physical gym locations
- **Staff:** Employees and system access
- **Member:** Customer records and membership status
- **MembershipPlan:** Product catalog for plans
- **Equipment:** Inventory and maintenance
- **Class:** Fitness class scheduling
- **Attendance:** Member engagement tracking
- **Payment:** Subscription and fee records

### Security
- Passwords are hashed (SHA-256), never stored in plain text
- Role-based access enforced at both application and database levels

## Application Flow
1. **Authentication:**
   - User enters email/password
   - Controller calls model authentication
   - Passwords are hashed and compared
2. **Dashboard & Operations:**
   - Analytics and data visualizations
   - CRUD operations for members, staff, equipment, classes
   - Real-time updates and validations

## Installation & Setup
1. **Prerequisites:** PostgreSQL installed and running
2. **Setup:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. **Initialize Database:**
   ```bash
   python3 init_db.py
   ```
4. **Launch Application:**
   ```bash
   python3 main.py
   ```

> **Note:** After installation, set up your own admin account. Default credentials are not provided for security reasons.

## Usage
- Access the dashboard for analytics and management
- Add/edit/delete members, staff, equipment, classes
- Track attendance and payments
- Use the documentation for advanced features and troubleshooting

## Contributing
Contributions are welcome! Please fork the repository and submit a pull request. For major changes, open an issue first to discuss what you would like to change.

## License
This project is licensed under the MIT License. See the `LICENSE` file for details.

---

For more details, see the documentation folder and the deployment guide.

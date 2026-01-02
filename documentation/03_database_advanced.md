# Advanced Database Features

To enhance performance, security, and maintainability, FitTrack Pro implements advanced database concepts beyond simple tables.

## 1. Database Views (Read-Only Abstractions)
Views are virtual tables that simplify complex queries. They are used extensively for the Analytics Dashboard.

-   **`v_branch_revenue`**:
    -   *Purpose:* Calculates total revenue per branch.
    -   *Logic:* Joins `Member`, `Branch`, and `MembershipPlan`. Applies discount logic: `fee - (fee * discount / 100)`.
-   **`v_popular_classes`**:
    -   *Purpose:* Identifies top 5 classes by attendance.
    -   *Logic:* Aggregates `Attendance` counts grouped by `Class`.
-   **`v_upcoming_maintenance`**:
    -   *Purpose:* Operational dashboard for technicians.
    -   *Logic:* Filters `MaintenanceLog` for `next_due_date >= CURRENT_DATE`.
-   **`v_active_members`**:
    -   *Purpose:* Quick lookup for receptionists.
    -   *Logic:* Pre-filters members with `status = 'Active'`.

## 2. Stored Procedures (Transactional Logic)
Stored Procedures encapsulate business logic within the database, ensuring atomic operations.

-   **`sp_add_member`**:
    -   *Function:* Inserts a new member and returns the generated ID.
    -   *Benefit:* Ensures all required fields are handled in a single transaction block.
-   **`sp_add_staff`**:
    -   *Function:* Securely adds staff with hashed passwords.
-   **`sp_checkin_member`**:
    -   *Function:* Records a timestamped check-in.
    -   *Benefit:* Guarantees the server time (`CURRENT_TIMESTAMP`) is used, preventing client-side manipulation.

## 3. Security & Role-Based Access Control (RBAC)
A critical requirement was "a single query can't delete the database". This is achieved via PostgreSQL Roles.

### The `gym_app_user` Role
Instead of connecting as `postgres` (Superuser), the application connects as `gym_app_user`.

-   **Permissions Granted:**
    -   `CONNECT`: Can access the database.
    -   `SELECT`, `INSERT`, `UPDATE`, `DELETE`: Can manipulate data.
-   **Permissions Denied (Implicitly):**
    -   `DROP TABLE`: Cannot delete tables.
    -   `DROP DATABASE`: Cannot destroy the database.
    -   `TRUNCATE`: Cannot mass-wipe data.

### Configuration Separation
-   **`config.py`**: Contains credentials for `gym_app_user`.
-   **`init_db.py`**: Uses `ADMIN_USER` (postgres) only for the initial setup script to create the schema and the app user.

This "Least Privilege" principle ensures that even if the application is compromised (e.g., SQL Injection), the attacker cannot destroy the database structure.

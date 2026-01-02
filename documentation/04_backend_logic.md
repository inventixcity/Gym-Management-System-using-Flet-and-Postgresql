# Backend Architecture & Data Access

The backend logic is written in Python and serves as the intermediary between the User Interface and the PostgreSQL Database.

## Data Access Layer (Models)
Located in `models/`, these classes are responsible for all database I/O.

### The `Database` Wrapper (`database.py`)
-   A singleton-style class that manages the `psycopg2` connection.
-   Handles connection pooling (basic) and error catching.
-   **Security:** Reads credentials from `config.py` to connect as the restricted `gym_app_user`.

### Model Implementation
Each database entity has a corresponding Model class (e.g., `MemberModel`, `StaffModel`).

**Key Patterns:**
1.  **Raw SQL & Files:** Complex queries are stored in `.sql` files (in `sql/` folder) rather than hardcoded strings. This keeps Python code clean and allows for easier SQL testing.
    -   *Example:* `MemberModel.get_all_members()` reads `sql/member/get_all.sql`.
2.  **Procedure Calls:** For insertions, Models call the Stored Procedures.
    -   *Example:* `MemberModel.create_member()` executes `CALL sp_add_member(...)`.
3.  **View Querying:** For analytics, Models select directly from Views.
    -   *Example:* `AnalyticsModel.get_revenue()` executes `SELECT * FROM v_branch_revenue`.

## Business Logic Layer (Controllers)
Located in `controllers/`, these classes orchestrate the application flow.

### `DashboardController`
-   The main controller for the application.
-   **Aggregation:** It combines data from multiple models to serve the UI.
    -   *Example:* `get_analytics_data()` calls 6 different methods from `AnalyticsModel` to package a complete dashboard payload.
-   **Error Handling:** Catches database exceptions and returns user-friendly status messages to the View.

### `AppController`
-   Manages global application state.
-   **Authentication:** Handles Login/Logout logic.
-   **Navigation:** Controls page routing (Onboarding -> Login -> Dashboard).

## Authentication Flow
1.  User enters credentials in UI.
2.  `StaffModel.authenticate()` is called.
3.  Input password is hashed (SHA-256).
4.  Hash is compared against the stored hash in the `Staff` table.
5.  If match, a session is created in `AppController`.

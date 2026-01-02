# Database Schema Design

The database is the core of FitTrack Pro, designed using **PostgreSQL**. It follows a normalized relational model to ensure data consistency and reduce redundancy.

## Entity-Relationship Overview
The schema consists of 10 main tables interconnected via Foreign Keys.

### 1. Core Infrastructure
-   **`Branch`**: Represents physical gym locations.
    -   *Key Columns:* `branch_id` (PK), `name`, `city`, `operating_hours`.
-   **`Staff`**: Employees working at branches.
    -   *Key Columns:* `staff_id` (PK), `branch_id` (FK), `role`, `password_hash`.
    -   *Constraint:* `ON DELETE CASCADE` on Branch (if a branch closes, staff records are removed).

### 2. Membership & People
-   **`MembershipPlan`**: Defines available subscription tiers (e.g., Gold, Silver).
    -   *Key Columns:* `plan_id` (PK), `fee`, `duration_months`.
-   **`Member`**: The customers of the gym.
    -   *Key Columns:* `member_id` (PK), `membership_plan_id` (FK), `status` ('Active', 'Inactive').
    -   *Constraint:* `ON DELETE SET NULL` on Plan (if a plan is removed, member history remains).

### 3. Financials
-   **`Subscription`**: Tracks the specific duration and validity of a member's plan.
    -   *Key Columns:* `subscription_id` (PK), `start_date`, `end_date`, `auto_renewal`.
-   **`Payment`**: Records of financial transactions.
    -   *Key Columns:* `payment_id` (PK), `amount`, `transaction_id`.

### 4. Operations (Classes & Attendance)
-   **`Class`**: Scheduled fitness sessions.
    -   *Key Columns:* `class_id` (PK), `trainer_id` (FK -> Staff), `start_time`, `capacity`.
-   **`Attendance`**: Tracks member visits to classes.
    -   *Key Columns:* `attendance_id` (PK), `checkin_time`, `performance_rating`.

### 5. Asset Management
-   **`Equipment`**: Physical assets (Treadmills, Weights).
    -   *Key Columns:* `equipment_id` (PK), `warranty_expiry`.
-   **`MaintenanceLog`**: History of repairs and service.
    -   *Key Columns:* `log_id` (PK), `next_due_date`, `cost`.

## Key Design Decisions
1.  **Cascading Deletes:** Used carefully. For example, deleting a `Member` cascades to delete their `Attendance` and `Subscription` records to maintain cleanliness.
2.  **Data Integrity:**
    -   `CHECK (fee >= 0)`: Prevents negative prices.
    -   `UNIQUE (email)`: Ensures no duplicate user accounts.
    -   `DEFAULT`: Used for `join_date` and `status` to simplify insertion.
3.  **Normalization:** Addresses are stored on the specific entities (`Branch`, `Member`) rather than a separate table to keep the design student-friendly yet functional.

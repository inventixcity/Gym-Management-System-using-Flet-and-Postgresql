# Project Report: FitTrack Pro Gym Management System

**COMSATS University Islamabad, Lahore Campus**  
**Department of Computer Science**  
**Subject:** Database Systems (CSC270)  
**Assignment #4**  

---

## 1. Abstract

**FitTrack Pro** is a comprehensive, full-stack desktop application designed to digitize and streamline the operations of a multi-branch fitness center. In an industry often plagued by fragmented record-keeping—where billing, attendance, and equipment maintenance are tracked in disparate systems—FitTrack Pro offers a unified solution. The system leverages a robust **PostgreSQL** database backend to ensure data integrity and a modern **Python (Flet)** frontend for an intuitive user experience. Key capabilities include member lifecycle management, real-time financial analytics, class scheduling, and equipment maintenance tracking. This project demonstrates the practical application of relational database theory, including normalization, ACID properties, and role-based security, to solve real-world business problems.

---

## 2. Domain Description

The domain of this project is **Fitness Center Management**. The system is designed for a gym chain that operates multiple branches. The core entities and processes involved in this domain include:

*   **Branch Operations:** Managing physical locations, operating hours, and contact details.
*   **Human Resources:** Managing staff roles (Managers, Trainers, Technicians), salaries, and authentication.
*   **Customer Relationship Management (CRM):** Handling member registrations, personal details, and membership status.
*   **Product Management:** Defining various membership plans (e.g., "Gold Monthly", "Silver Yearly") with different pricing and durations.
*   **Financials:** Processing subscription payments, tracking revenue, and auditing deletions.
*   **Scheduling:** Organizing fitness classes, assigning trainers, and managing capacity.
*   **Attendance:** Tracking member check-ins and check-outs for classes to monitor engagement.
*   **Asset Management:** Tracking gym equipment inventory, warranty status, and maintenance logs to ensure safety and operational continuity.

---

## 3. Requirement Specification

### Functional Requirements
1.  **User Authentication:** The system must support secure login for staff members using hashed passwords.
2.  **Member Management:** Staff must be able to register new members, update their details, and assign membership plans.
3.  **Billing & Payments:** The system must record payments, link them to subscriptions, and handle renewals.
4.  **Class Scheduling:** Trainers must be assigned to classes, and the system must prevent overbooking based on room capacity.
5.  **Attendance Tracking:** The system must record the exact time of member check-ins.
6.  **Maintenance Tracking:** The system must log equipment repairs and alert staff of upcoming due dates.
7.  **Reporting:** The system must generate real-time reports on revenue, popular classes, and active members.

### Non-Functional Requirements
1.  **Data Integrity:** The database must enforce referential integrity (Foreign Keys) to prevent orphaned records.
2.  **Security:** Sensitive actions (like deleting payments) must be audited. The database admin account must be protected from deletion.
3.  **Performance:** Queries for common tasks (search, login) must be optimized using indexes.
4.  **Scalability:** The design must support adding new branches without schema changes.

---

## 4. Assumptions

1.  **Single Active Plan:** A member holds only one active membership plan at a time.
2.  **Branch-Specific Staff:** A staff member is employed by exactly one branch.
3.  **Unique Identifiers:** Email addresses and Phone numbers are unique across the entire system (no two members share an email).
4.  **Currency:** All financial transactions are processed in a single currency (PKR/USD).
5.  **Class Capacity:** Every class has a fixed capacity that cannot be exceeded.
6.  **Maintenance:** Equipment belongs to a specific branch and cannot be moved without updating the record.

---

## 5. Entity Relationship Diagram (ERD)

### 5.1 Entities & Attributes

| Entity | Attributes |
| :--- | :--- |
| **Branch** | `branch_id` (PK), `name`, `city`, `address`, `operating_hours` |
| **Staff** | `staff_id` (PK), `branch_id` (FK), `name`, `role`, `email`, `salary` |
| **Member** | `member_id` (PK), `branch_id` (FK), `plan_id` (FK), `name`, `phone`, `status` |
| **MembershipPlan** | `plan_id` (PK), `name`, `fee`, `duration_months` |
| **Subscription** | `subscription_id` (PK), `member_id` (FK), `start_date`, `end_date` |
| **Payment** | `payment_id` (PK), `member_id` (FK), `amount`, `date` |
| **Class** | `class_id` (PK), `trainer_id` (FK), `class_name`, `start_time`, `capacity` |
| **Attendance** | `attendance_id` (PK), `class_id` (FK), `member_id` (FK), `checkin_time` |
| **Equipment** | `equipment_id` (PK), `branch_id` (FK), `name`, `warranty_expiry` |
| **MaintenanceLog** | `log_id` (PK), `equipment_id` (FK), `cost`, `next_due_date` |

### 5.2 Relationships & Labels

*   **Branch --(1:M)--> Staff:** A branch employs many staff members.
*   **Branch --(1:M)--> Member:** A branch registers many members.
*   **Member --(M:1)--> MembershipPlan:** Many members can subscribe to one plan type.
*   **Member --(1:M)--> Subscription:** A member can have multiple subscription records (history).
*   **Member --(1:M)--> Payment:** A member makes many payments.
*   **Class --(M:1)--> Staff (Trainer):** Many classes are taught by one trainer.
*   **Member --(M:N)--> Class:** Modeled via the **Attendance** associative entity.
*   **Equipment --(1:M)--> MaintenanceLog:** One piece of equipment has many maintenance records.

### 5.3 Validation (Constraints)

*   **Primary Keys:** All tables have a `SERIAL PRIMARY KEY`.
*   **Foreign Keys:** Enforced with `ON DELETE CASCADE` or `SET NULL` to maintain integrity.
*   **Unique Constraints:** `Staff.email`, `Member.phone`, `Branch.name`.
*   **Check Constraints:**
    *   `MembershipPlan.fee >= 0` (Price cannot be negative).
    *   `Attendance.performance_rating BETWEEN 1 AND 5`.
*   **Triggers:**
    *   `trg_prevent_overbooking`: Raises exception if class is full.
    *   `trg_protect_admin`: Prevents deletion of the admin account.

### 5.4 Description
The ERD represents a normalized relational model. The central hub is the **Branch**, which connects physical assets (Equipment) and people (Staff, Members). The **Member** entity is the core of the business logic, linking to **Financials** (Subscription, Payment) and **Operations** (Attendance). The design uses associative entities like **Attendance** to resolve many-to-many relationships between Members and Classes.

---

## 6. Screen Shots of the Developed Frontend / GUI

*(Note: Insert screenshots from the running application here)*

1.  **Login Screen:** Shows email/password fields.
2.  **Dashboard:** Shows the main overview with charts.
3.  **Member Registration Form:** Shows fields for Name, Plan, Phone, etc.
4.  **Class Schedule:** Shows the list of classes with Trainer names.

---

## 7. Screen Shots of the Developed Reports

*(Note: Insert screenshots of the Analytics tab or generated reports here)*

1.  **Revenue by Branch Report:** A bar chart visualization showing income per location.
2.  **Popular Classes Report:** A list showing classes ranked by attendance.
3.  **Maintenance Alert Report:** A table showing equipment due for service soon.

---

## 8. Normalization (Up to 3NF)

The database design process followed strict normalization rules to eliminate redundancy and anomalies.

### Step 1: Unnormalized Form (UNF)
Imagine a single "Universal Table" containing all data:
`GymData(BranchName, BranchCity, StaffName, StaffRole, MemberName, MemberAddress, PlanName, PlanFee, ClassName, CheckInTime)`

*   **Problems:**
    *   **Redundancy:** Branch address is repeated for every member.
    *   **Update Anomaly:** Changing a plan's fee requires updating thousands of member rows.
    *   **Insertion Anomaly:** Cannot add a new Plan type without having a member subscribe to it.

### Step 2: First Normal Form (1NF)
**Rule:** Atomic values, no repeating groups, unique primary key.
*   **Action:** We ensured that fields like `MemberAddress` are single values (not "St 1, City, Country" stored as a list). We separated distinct entities into their own tables.
*   **Result:**
    *   `Member(MemberID, Name, Phone, PlanName, PlanFee, BranchName, BranchCity)`
    *   `Class(ClassID, ClassName, TrainerName)`

### Step 3: Second Normal Form (2NF)
**Rule:** Must be in 1NF AND have no partial dependencies (all non-key attributes must depend on the *whole* primary key).
*   **Analysis:** In the `Member` table above, `PlanFee` depends on `PlanName`, not on the specific `MemberID`. `BranchCity` depends on `BranchName`.
*   **Action:** We extracted these dependencies into separate tables.
*   **Result:**
    *   `MembershipPlan(PlanID, PlanName, Fee)`
    *   `Branch(BranchID, BranchName, City)`
    *   `Member(MemberID, Name, PlanID, BranchID)` -> Now `PlanID` is a Foreign Key.

### Step 4: Third Normal Form (3NF)
**Rule:** Must be in 2NF AND have no transitive dependencies (non-key attributes should not depend on other non-key attributes).
*   **Analysis:** Consider the `Class` table: `Class(ClassID, ClassName, TrainerName, TrainerPhone)`.
    *   `TrainerPhone` depends on `TrainerName`, which depends on `ClassID` (in the context of who is teaching). This is a transitive dependency.
*   **Action:** We created a separate `Staff` table.
*   **Result:**
    *   `Staff(StaffID, Name, Phone, Role)`
    *   `Class(ClassID, ClassName, StaffID)`
*   **Final Schema:** All tables in `schema.sql` are in 3NF. For example, `Member` only contains data about the member. Plan details are referenced via ID, ensuring that if a Plan's fee changes, it is updated in one place (`MembershipPlan` table) and reflects everywhere.

---

## 9. Denormalization Opportunities

While the current design is normalized to 3NF, denormalization can be applied for performance optimization in read-heavy scenarios.

1.  **Current Denormalization:**
    *   **`Member.discount`**: Strictly speaking, discounts might be part of a "Promotion" entity. However, we stored `discount` directly on the `Member` table to allow individual overrides without creating a complex promotion engine.

2.  **Opportunities for Future Optimization:**
    *   **Calculated Revenue:** Currently, revenue is calculated on-the-fly using a View (`v_branch_revenue`). If the dataset grows to millions of rows, summing payments every time will be slow.
        *   *Proposal:* Add a `total_revenue_ytd` column to the `Branch` table and update it via a Trigger whenever a Payment is made.
    *   **Current Plan Name:** To display a member list, we JOIN `Member` and `MembershipPlan`.
        *   *Proposal:* Store `current_plan_name` in the `Member` table. This creates redundancy (if Plan name changes, we must update all members), but it makes the "Get All Members" query much faster by removing a JOIN.

---

## 10. Conclusion

The **FitTrack Pro** project successfully demonstrates the implementation of a robust database system. By adhering to the MVC architecture and 3NF normalization, the system achieves a balance between data integrity and application performance. The use of advanced database features like **Stored Procedures** for transactional logic and **Triggers** for automated auditing ensures the system is secure and reliable. The project fulfills all functional requirements, providing a seamless experience for gym administrators.

---

## 11. Recommendations

1.  **Mobile Application:** Extend the system with a mobile app for members to view their subscription status and book classes remotely.
2.  **Biometric Integration:** Replace manual check-ins with fingerprint or Face ID scanners linked directly to the `Attendance` table.
3.  **Automated Backups:** Implement a cron job to dump the PostgreSQL database daily to cloud storage to prevent data loss.
4.  **Payment Gateway:** Integrate Stripe or PayPal to allow automatic online payments instead of manual entry.


# Frontend Interface & User Experience

The User Interface is built using **Flet**, a framework that allows building interactive apps in Python. It provides a modern, responsive design suitable for desktop usage.

## UI Architecture
The UI is component-based, with each "View" class representing a full screen.

### 1. Navigation & Layout
-   **Sidebar:** A persistent left-hand navigation menu.
-   **Content Area:** The main dynamic region that changes based on the selected sidebar item.
-   **Responsive Design:** The layout adapts to window resizing.

### 2. Key Views

#### **Dashboard Overview (`DashboardView._load_overview_view`)**
-   **Visualizations:**
    -   *Bar Chart:* Revenue by Branch.
    -   *Pie Charts:* Member Plans & Status distribution.
    -   *Line Chart:* Peak Hours (Check-ins vs Time).
-   **Lists:**
    -   Popular Classes (Top 5).
    -   Upcoming Maintenance (Alerts).
-   **Interactivity:** Tooltips on charts and a manual Refresh button.

#### **Data Management Views**
-   **Staff/Member/Equipment Views:**
    -   **DataTables:** Display records in a grid.
    -   **Search:** Real-time filtering using SQL `LIKE` queries.
    -   **Forms:** Dialog-based forms for adding/editing records.
    -   **Validation:** Input fields check for correct types (e.g., Numbers for cost, Dates for birthdays).

#### **Login & Onboarding**
-   **Onboarding:** A carousel of Lottie animations introducing the app.
-   **Login:** Secure entry point. Validates credentials before granting access to the Dashboard.

## User Flow
1.  **Launch:** App opens to Onboarding (first run) or Login.
2.  **Auth:** Admin logs in.
3.  **Dashboard:** Immediate view of gym health (Revenue, Alerts).
4.  **Action:** Admin navigates to "Members" to register a new sign-up.
5.  **Operation:** Admin navigates to "Attendance" to check-in the member for a class.
6.  **Maintenance:** Admin checks "Equipment" to log a repair.
7.  **Logout:** Session ends, returning to Login screen.

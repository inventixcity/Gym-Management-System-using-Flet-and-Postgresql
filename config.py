import os

# Database Configuration
# Azure Database Credentials hardcoded for distribution
DB_HOST = os.getenv("DB_HOST", "")
DB_NAME = os.getenv("DB_NAME", "") # Azure default DB is often 'postgres' or the one you created
DB_PORT = os.getenv("DB_PORT", "")

# Application User (Limited Permissions - Cannot DROP tables/DB)
DB_USER = os.getenv("DB_USER", "gym_app_user")
DB_PASS = os.getenv("DB_PASS", "StudentStrongPass@123")

# Admin User (For Database Initialization only)
ADMIN_USER = os.getenv("ADMIN_USER", "")
ADMIN_PASS = os.getenv("ADMIN_PASS", "") # Replace with your actual postgres password

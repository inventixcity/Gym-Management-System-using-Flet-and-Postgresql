from database import Database
from config import ADMIN_USER, ADMIN_PASS, DB_USER, DB_PASS
import hashlib

def init_db():
    # Connect as Admin to perform DDL and User Management
    db = Database()
    if db.connect(user=ADMIN_USER, password=ADMIN_PASS):
        try:
            # 1. Execute Schema (Tables)
            print("Executing schema.sql...")
            with open('schema.sql', 'r') as f:
                schema_sql = f.read()
            db.cursor.execute(schema_sql)
            
            # 2. Execute Procedures and Views
            print("Executing procedures_and_views.sql...")
            with open('sql/procedures_and_views.sql', 'r') as f:
                proc_sql = f.read()
            db.cursor.execute(proc_sql)

            # 3. Execute Triggers
            print("Executing triggers.sql...")
            with open('sql/triggers.sql', 'r') as f:
                trig_sql = f.read()
            db.cursor.execute(trig_sql)

            # 3.1 Execute Indexes
            print("Executing indexes.sql...")
            with open('sql/indexes.sql', 'r') as f:
                idx_sql = f.read()
            db.cursor.execute(idx_sql)

            # 4. Create Application User (Limited Permissions)
            print(f"Setting up application user '{DB_USER}'...")
            try:
                # Check if user exists
                db.cursor.execute("SELECT 1 FROM pg_roles WHERE rolname=%s", (DB_USER,))
                if not db.cursor.fetchone():
                    db.cursor.execute(f"CREATE ROLE {DB_USER} WITH LOGIN PASSWORD '{DB_PASS}'")
                
                # Grant Permissions
                # Use the configured DB_NAME
                from config import DB_NAME
                db.cursor.execute(f"GRANT CONNECT ON DATABASE {DB_NAME} TO {DB_USER}")
                db.cursor.execute(f"GRANT USAGE ON SCHEMA public TO {DB_USER}")
                db.cursor.execute(f"GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO {DB_USER}")
                db.cursor.execute(f"GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA public TO {DB_USER}")
                
                # Ensure user cannot drop tables (Revoke if necessary, though default is safe)
                # db.cursor.execute(f"REVOKE DROP ON ALL TABLES IN SCHEMA public FROM {DB_USER}") 
            except Exception as e:
                print(f"User setup warning (might already exist): {e}")

            # 5. Insert Default Data
            # Create default admin (set up your own credentials after install)
            # password_hash = hashlib.sha256("your_admin_password_here".encode()).hexdigest()
            # Check if branch exists or create one
            db.cursor.execute("SELECT branch_id FROM Branch LIMIT 1")
            result = db.cursor.fetchone()
            if not result:
                # Create Main Branch with password
                branch_password_hash = hashlib.sha256("branch123".encode()).hexdigest()
                db.cursor.execute("""
                    INSERT INTO Branch (name, city, address, postal_code, contact_no, email, operating_hours, password_hash)
                    VALUES ('Main Branch', 'New York', '123 Main St', '10001', '555-0100', 'contact@fittrack.com', '6AM - 10PM', %s)
                    RETURNING branch_id;
                """, (branch_password_hash,))
                branch_id = db.cursor.fetchone()[0]
            else:
                branch_id = result[0]

            # Create Admin Staff
            db.cursor.execute("""
                INSERT INTO Staff (branch_id, name, role, phone, email, salary, hire_date, password_hash)
                VALUES (%s, 'System Admin', 'Manager', '555-0000', 'admin@fittrack.com', 60000, CURRENT_DATE, %s)
                ON CONFLICT (email) DO NOTHING;
            """, (branch_id, password_hash))

            db.conn.commit()
            print("Database initialized successfully with Views, Procedures, Triggers, and Security.")
            
            # Verify tables
            db.cursor.execute("""
                SELECT table_name 
                FROM information_schema.tables 
                WHERE table_schema = 'public'
            """)
            tables = db.cursor.fetchall()
            print("\nCreated Tables:")
            for table in tables:
                print(f"- {table[0]}")
                
        except Exception as e:
            print(f"Error initializing database: {e}")
            db.conn.rollback()
        finally:
            db.close()

if __name__ == "__main__":
    init_db()

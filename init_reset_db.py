from database import Database
from config import ADMIN_USER, ADMIN_PASS, DB_USER
import subprocess

def init_reset_table():
    db = Database()
    # Connect as Admin
    if db.connect(user=ADMIN_USER, password=ADMIN_PASS):
        try:
            # Extract SQL from schema.sql using sed
            # This ensures we use the definition from the schema file
            process = subprocess.Popen(
                ["sed", "-n", "/CREATE TABLE PasswordResetRequests/,/);/p", "schema.sql"],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            sql, stderr = process.communicate()
            
            if not sql:
                print("Error extracting SQL from schema.sql")
                print(stderr)
                return

            print(f"Executing SQL:\n{sql}")
            db.cursor.execute(sql)
            
            # Grant permissions to the app user
            db.cursor.execute(f"GRANT SELECT, INSERT, UPDATE, DELETE ON PasswordResetRequests TO {DB_USER}")
            db.cursor.execute(f"GRANT USAGE, SELECT ON SEQUENCE passwordresetrequests_request_id_seq TO {DB_USER}")
            
            db.conn.commit()
            print("PasswordResetRequests table created successfully.")
        except Exception as e:
            print(f"Error creating table: {e}")
            db.conn.rollback()
        finally:
            db.close()

if __name__ == "__main__":
    init_reset_table()

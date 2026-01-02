from database import Database
import hashlib

class BranchModel:
    def __init__(self):
        self.db = Database()

    def authenticate(self, email, password):
        password_hash = hashlib.sha256(password.encode()).hexdigest()
        with open("sql/branch/authenticate.sql", "r") as f:
            query = f.read()
        if self.db.connect():
            try:
                self.db.cursor.execute(query, (email, password_hash))
                result = self.db.cursor.fetchone()
                if result:
                    columns = ["branch_id", "name", "city", "email"]
                    return dict(zip(columns, result))
                return None
            except Exception as e:
                print(f"Error authenticating branch: {e}")
                return None
            finally:
                self.db.close()

    def update_password(self, email, new_password):
        password_hash = hashlib.sha256(new_password.encode()).hexdigest()
        with open("sql/branch/update_password.sql", "r") as f:
            query = f.read()
        if self.db.connect():
            try:
                self.db.cursor.execute(query, (password_hash, email))
                self.db.conn.commit()
                return self.db.cursor.rowcount > 0
            except Exception as e:
                print(f"Error updating branch password: {e}")
                self.db.conn.rollback()
                return False
            finally:
                self.db.close()

    def create_branch(self, name, city, address, postal_code, contact_no, email, operating_hours, password=None):
        if password is None:
            raise ValueError("Password must be set for new branch. Do not use hardcoded defaults.")
        password_hash = hashlib.sha256(password.encode()).hexdigest()
        with open("sql/branch/create.sql", "r") as f:
            query = f.read()
        params = (name, city, address, postal_code, contact_no, email, operating_hours, password_hash)
        if self.db.connect():
            try:
                self.db.cursor.execute(query, params)
                branch_id = self.db.cursor.fetchone()[0]
                self.db.conn.commit()
                return branch_id
            except Exception as e:
                print(f"Error creating branch: {e}")
                self.db.conn.rollback()
                raise e
            finally:
                self.db.close()

    def get_all_branches(self):
        with open("sql/branch/get_all.sql", "r") as f:
            query = f.read()
        if self.db.connect():
            try:
                self.db.cursor.execute(query)
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error fetching branches: {e}")
                return []
            finally:
                self.db.close()

    def search_branches(self, search_term):
        with open("sql/branch/search.sql", "r") as f:
            query = f.read()
        if self.db.connect():
            try:
                search_pattern = f"%{search_term}%"
                self.db.cursor.execute(query, (search_pattern, search_pattern))
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error searching branches: {e}")
                return []
            finally:
                self.db.close()


    def update_branch(self, branch_id, name, city, address, postal_code, contact_no, email, operating_hours):
        with open("sql/branch/update.sql", "r") as f:
            query = f.read()
        params = (name, city, address, postal_code, contact_no, email, operating_hours, branch_id)
        if self.db.connect():
            try:
                self.db.cursor.execute(query, params)
                self.db.conn.commit()
                return True
            except Exception as e:
                print(f"Error updating branch: {e}")
                self.db.conn.rollback()
                return False
            finally:
                self.db.close()

    def create_password_reset_request(self, email):
        # First check if email exists in Branch table
        check_sql = "SELECT 1 FROM Branch WHERE email = %s"
        insert_sql = "INSERT INTO PasswordResetRequests (email, user_type) VALUES (%s, 'Branch')"
        
        if self.db.connect():
            try:
                self.db.cursor.execute(check_sql, (email,))
                if not self.db.cursor.fetchone():
                    return False # Email not found
                
                self.db.cursor.execute(insert_sql, (email,))
                self.db.conn.commit()
                return True
            except Exception as e:
                print(f"Error creating password reset request: {e}")
                self.db.conn.rollback()
                return False
            finally:
                self.db.close()

    def get_pending_password_reset_requests(self):
        sql = "SELECT * FROM PasswordResetRequests WHERE status = 'Pending' ORDER BY created_at DESC"
        if self.db.connect():
            try:
                self.db.cursor.execute(sql)
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error fetching password reset requests: {e}")
                return []
            finally:
                self.db.close()

    def resolve_password_reset_request(self, request_id, status):
        sql = "UPDATE PasswordResetRequests SET status = %s WHERE request_id = %s"
        if self.db.connect():
            try:
                self.db.cursor.execute(sql, (status, request_id))
                self.db.conn.commit()
                return True
            except Exception as e:
                print(f"Error resolving password reset request: {e}")
                self.db.conn.rollback()
                return False
            finally:
                self.db.close()

    def delete_branch(self, branch_id):
        with open("sql/branch/delete.sql", "r") as f:
            query = f.read()
        if self.db.connect():
            try:
                self.db.cursor.execute(query, (branch_id,))
                self.db.conn.commit()
                return True
            except Exception as e:
                print(f"Error deleting branch: {e}")
                self.db.conn.rollback()
                return False
            finally:
                self.db.close()

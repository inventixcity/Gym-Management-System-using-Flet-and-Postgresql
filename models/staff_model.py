from database import Database
import hashlib

class StaffModel:
    def __init__(self):
        self.db = Database()

    def create_staff(self, branch_id, name, role, phone, email, salary, hire_date, password="password123"):
        password_hash = hashlib.sha256(password.encode()).hexdigest()
        with open("sql/staff/create.sql", "r") as f:
            query = f.read()
        params = (branch_id, name, role, phone, email, salary, hire_date, password_hash)
        if self.db.connect():
            try:
                self.db.cursor.execute(query, params)
                staff_id = self.db.cursor.fetchone()[0]
                self.db.conn.commit()
                return staff_id
            except Exception as e:
                print(f"Error creating staff: {e}")
                self.db.conn.rollback()
                raise e # Propagate error to controller
            finally:
                self.db.close()

    def authenticate(self, email, password):
        password_hash = hashlib.sha256(password.encode()).hexdigest()
        with open("sql/staff/authenticate.sql", "r") as f:
            query = f.read()
        if self.db.connect():
            try:
                self.db.cursor.execute(query, (email, password_hash))
                result = self.db.cursor.fetchone()
                if result:
                    columns = ["staff_id", "name", "role"]
                    return dict(zip(columns, result))
                return None
            except Exception as e:
                print(f"Error authenticating: {e}")
                return None
            finally:
                self.db.close()

    def update_password(self, email, new_password):
        password_hash = hashlib.sha256(new_password.encode()).hexdigest()
        with open("sql/staff/update_password.sql", "r") as f:
            query = f.read()
        if self.db.connect():
            try:
                self.db.cursor.execute(query, (password_hash, email))
                self.db.conn.commit()
                return self.db.cursor.rowcount > 0
            except Exception as e:
                print(f"Error updating password: {e}")
                self.db.conn.rollback()
                return False
            finally:
                self.db.close()

    def get_all_staff(self):
        with open("sql/staff/get_all.sql", "r") as f:
            query = f.read()
        if self.db.connect():
            try:
                self.db.cursor.execute(query)
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error fetching staff: {e}")
                return []
            finally:
                self.db.close()

    def get_staff_by_branch(self, branch_id):
        with open("sql/staff/get_by_branch.sql", "r") as f:
            query = f.read()
        if self.db.connect():
            try:
                self.db.cursor.execute(query, (branch_id,))
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error fetching branch staff: {e}")
                return []
            finally:
                self.db.close()

    def search_staff(self, search_term):
        with open("sql/staff/search.sql", "r") as f:
            query = f.read()
        if self.db.connect():
            try:
                search_pattern = f"%{search_term}%"
                self.db.cursor.execute(query, (search_pattern, search_pattern, search_pattern))
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error searching staff: {e}")
                return []
            finally:
                self.db.close()


    def get_staff_by_role(self, role):
        with open("sql/staff/get_by_role.sql", "r") as f:
            query = f.read()
        if self.db.connect():
            try:
                self.db.cursor.execute(query, (role,))
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error fetching staff by role: {e}")
                return []
            finally:
                self.db.close()

    def update_staff(self, staff_id, branch_id, name, role, phone, email, salary, hire_date):
        with open("sql/staff/update.sql", "r") as f:
            query = f.read()
        params = (branch_id, name, role, phone, email, salary, hire_date, staff_id)
        if self.db.connect():
            try:
                self.db.cursor.execute(query, params)
                self.db.conn.commit()
                return True
            except Exception as e:
                print(f"Error updating staff: {e}")
                self.db.conn.rollback()
                return False
            finally:
                self.db.close()

    def delete_staff(self, staff_id):
        with open("sql/staff/delete.sql", "r") as f:
            query = f.read()
        if self.db.connect():
            try:
                self.db.cursor.execute(query, (staff_id,))
                self.db.conn.commit()
                return True
            except Exception as e:
                print(f"Error deleting staff: {e}")
                self.db.conn.rollback()
                return False
            finally:
                self.db.close()

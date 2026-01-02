from database import Database

class MembershipPlanModel:
    def __init__(self):
        self.db = Database()

    def create_plan(self, name, duration_months, fee, signup_fee, description, features, is_active):
        with open("sql/membership_plan/create.sql", "r") as f:
            query = f.read()
        params = (name, duration_months, fee, signup_fee, description, features, is_active)
        if self.db.connect():
            try:
                self.db.cursor.execute(query, params)
                plan_id = self.db.cursor.fetchone()[0]
                self.db.conn.commit()
                return plan_id
            except Exception as e:
                print(f"Error creating membership plan: {e}")
                self.db.conn.rollback()
                raise e
            finally:
                self.db.close()

    def get_all_plans(self):
        with open("sql/membership_plan/get_all.sql", "r") as f:
            query = f.read()
        if self.db.connect():
            try:
                self.db.cursor.execute(query)
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error fetching membership plans: {e}")
                return []
            finally:
                self.db.close()

    def search_plans(self, search_term):
        with open("sql/membership_plan/search.sql", "r") as f:
            query = f.read()
        if self.db.connect():
            try:
                search_pattern = f"%{search_term}%"
                self.db.cursor.execute(query, (search_pattern,))
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error searching membership plans: {e}")
                return []
            finally:
                self.db.close()


    def update_plan(self, plan_id, name, duration_months, fee, signup_fee, description, features, is_active):
        with open("sql/membership_plan/update.sql", "r") as f:
            query = f.read()
        params = (name, duration_months, fee, signup_fee, description, features, is_active, plan_id)
        if self.db.connect():
            try:
                self.db.cursor.execute(query, params)
                self.db.conn.commit()
                return True
            except Exception as e:
                print(f"Error updating membership plan: {e}")
                self.db.conn.rollback()
                raise e
            finally:
                self.db.close()

    def delete_plan(self, plan_id):
        with open("sql/membership_plan/delete.sql", "r") as f:
            query = f.read()
        if self.db.connect():
            try:
                self.db.cursor.execute(query, (plan_id,))
                self.db.conn.commit()
                return True
            except Exception as e:
                print(f"Error deleting membership plan: {e}")
                self.db.conn.rollback()
                return False
            finally:
                self.db.close()

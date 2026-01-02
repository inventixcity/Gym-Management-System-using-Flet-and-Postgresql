from database import Database

class EquipmentModel:
    def __init__(self):
        self.db = Database()

    def create_equipment(self, branch_id, name, manufacturer, model_no, purchase_date, warranty_expiry, condition, last_service_date):
        with open("sql/equipment/create.sql", "r") as f:
            query = f.read()
        params = (branch_id, name, manufacturer, model_no, purchase_date, warranty_expiry, condition, last_service_date)
        if self.db.connect():
            try:
                self.db.cursor.execute(query, params)
                equipment_id = self.db.cursor.fetchone()[0]
                self.db.conn.commit()
                return equipment_id
            except Exception as e:
                print(f"Error creating equipment: {e}")
                self.db.conn.rollback()
                raise e
            finally:
                self.db.close()

    def get_all_equipment(self):
        with open("sql/equipment/get_all.sql", "r") as f:
            query = f.read()
        if self.db.connect():
            try:
                self.db.cursor.execute(query)
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error fetching equipment: {e}")
                return []
            finally:
                self.db.close()

    def get_equipment_by_branch(self, branch_id):
        with open("sql/equipment/get_by_branch.sql", "r") as f:
            query = f.read()
        if self.db.connect():
            try:
                self.db.cursor.execute(query, (branch_id,))
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error fetching branch equipment: {e}")
                return []
            finally:
                self.db.close()

    def search_equipment(self, search_term):
        with open("sql/equipment/search.sql", "r") as f:
            query = f.read()
        if self.db.connect():
            try:
                search_pattern = f"%{search_term}%"
                self.db.cursor.execute(query, (search_pattern, search_pattern, search_pattern))
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error searching equipment: {e}")
                return []
            finally:
                self.db.close()


    def update_equipment(self, equipment_id, branch_id, name, manufacturer, model_no, purchase_date, warranty_expiry, condition, last_service_date):
        with open("sql/equipment/update.sql", "r") as f:
            query = f.read()
        params = (branch_id, name, manufacturer, model_no, purchase_date, warranty_expiry, condition, last_service_date, equipment_id)
        if self.db.connect():
            try:
                self.db.cursor.execute(query, params)
                self.db.conn.commit()
                return True
            except Exception as e:
                print(f"Error updating equipment: {e}")
                self.db.conn.rollback()
                raise e
            finally:
                self.db.close()

    def delete_equipment(self, equipment_id):
        with open("sql/equipment/delete.sql", "r") as f:
            query = f.read()
        if self.db.connect():
            try:
                self.db.cursor.execute(query, (equipment_id,))
                self.db.conn.commit()
                return True
            except Exception as e:
                print(f"Error deleting equipment: {e}")
                self.db.conn.rollback()
                return False
            finally:
                self.db.close()

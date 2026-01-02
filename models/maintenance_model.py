from database import Database
import os

class MaintenanceModel:
    def __init__(self):
        self.db = Database()
        self.sql_path = "sql"

    def _read_sql(self, folder, filename):
        with open(os.path.join(self.sql_path, folder, filename), 'r') as f:
            return f.read()

    def create_log(self, equipment_id, staff_id, service_date, cost, technician_name, remarks, next_due_date):
        if self.db.connect():
            try:
                sql = self._read_sql("maintenance", "create.sql")
                self.db.cursor.execute(sql, (equipment_id, staff_id, service_date, cost, technician_name, remarks, next_due_date))
                self.db.conn.commit()
                return True
            except Exception as e:
                self.db.conn.rollback()
                print(f"Error creating maintenance log: {e}")
                return False
            finally:
                self.db.close()
        return False

    def get_logs_by_equipment(self, equipment_id):
        if self.db.connect():
            try:
                sql = self._read_sql("maintenance", "get_by_equipment.sql")
                self.db.cursor.execute(sql, (equipment_id,))
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error getting maintenance logs: {e}")
                return []
            finally:
                self.db.close()
        return []

    def update_log(self, log_id, staff_id, service_date, cost, technician_name, remarks, next_due_date):
        if self.db.connect():
            try:
                sql = self._read_sql("maintenance", "update.sql")
                self.db.cursor.execute(sql, (staff_id, service_date, cost, technician_name, remarks, next_due_date, log_id))
                self.db.conn.commit()
                return True
            except Exception as e:
                self.db.conn.rollback()
                print(f"Error updating maintenance log: {e}")
                return False
            finally:
                self.db.close()
        return False

    def delete_log(self, log_id):
        if self.db.connect():
            try:
                sql = self._read_sql("maintenance", "delete.sql")
                self.db.cursor.execute(sql, (log_id,))
                self.db.conn.commit()
                return True
            except Exception as e:
                self.db.conn.rollback()
                print(f"Error deleting maintenance log: {e}")
                return False
            finally:
                self.db.close()
        return False

    # Aliases for compatibility with views
    def get_maintenance_by_equipment(self, equipment_id):
        return self.get_logs_by_equipment(equipment_id)

    def create_maintenance_log(self, equipment_id, staff_id, service_date, cost, technician_name, remarks, next_due_date):
        return self.create_log(equipment_id, staff_id, service_date, cost, technician_name, remarks, next_due_date)

    def delete_maintenance_log(self, log_id):
        return self.delete_log(log_id)

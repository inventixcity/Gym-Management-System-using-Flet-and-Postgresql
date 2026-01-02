from database import Database
import os

class ClassModel:
    def __init__(self):
        self.db = Database()
        self.sql_path = "sql"

    def _read_sql(self, folder, filename):
        with open(os.path.join(self.sql_path, folder, filename), 'r') as f:
            return f.read()

    def get_all_classes(self):
        if self.db.connect():
            try:
                sql = self._read_sql("class", "get_all.sql")
                self.db.cursor.execute(sql)
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error getting all classes: {e}")
                return []
            finally:
                self.db.close()
        return []

    def create_class(self, branch_id, trainer_id, class_name, start_time, end_time, capacity, room_number):
        if self.db.connect():
            try:
                sql = self._read_sql("class", "create.sql")
                self.db.cursor.execute(sql, (branch_id, trainer_id, class_name, start_time, end_time, capacity, room_number))
                self.db.conn.commit()
                return True
            except Exception as e:
                self.db.conn.rollback()
                print(f"Error creating class: {e}")
                return False
            finally:
                self.db.close()
        return False

    def update_class(self, class_id, branch_id, trainer_id, class_name, start_time, end_time, capacity, room_number):
        if self.db.connect():
            try:
                sql = self._read_sql("class", "update.sql")
                self.db.cursor.execute(sql, (branch_id, trainer_id, class_name, start_time, end_time, capacity, room_number, class_id))
                self.db.conn.commit()
                return True
            except Exception as e:
                self.db.conn.rollback()
                print(f"Error updating class: {e}")
                return False
            finally:
                self.db.close()
        return False

    def delete_class(self, class_id):
        if self.db.connect():
            try:
                sql = self._read_sql("class", "delete.sql")
                self.db.cursor.execute(sql, (class_id,))
                self.db.conn.commit()
                return True
            except Exception as e:
                self.db.conn.rollback()
                print(f"Error deleting class: {e}")
                return False
            finally:
                self.db.close()
        return False

    def search_classes(self, term):
        if self.db.connect():
            try:
                sql = self._read_sql("class", "search.sql")
                search_term = f"%{term}%"
                self.db.cursor.execute(sql, (search_term, search_term))
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error searching classes: {e}")
                return []
            finally:
                self.db.close()
        return []

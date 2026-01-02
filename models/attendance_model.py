from database import Database
import os

class AttendanceModel:
    def __init__(self):
        self.db = Database()
        self.sql_path = "sql"

    def _read_sql(self, folder, filename):
        with open(os.path.join(self.sql_path, folder, filename), 'r') as f:
            return f.read()

    def checkin_member(self, class_id, member_id):
        if self.db.connect():
            try:
                sql = self._read_sql("attendance", "checkin.sql")
                self.db.cursor.execute(sql, (class_id, member_id))
                self.db.conn.commit()
                return True
            except Exception as e:
                self.db.conn.rollback()
                print(f"Error checking in member: {e}")
                return False
            finally:
                self.db.close()
        return False

    def checkout_member(self, attendance_id, rating, notes):
        if self.db.connect():
            try:
                sql = self._read_sql("attendance", "checkout.sql")
                self.db.cursor.execute(sql, (rating, notes, attendance_id))
                self.db.conn.commit()
                return True
            except Exception as e:
                self.db.conn.rollback()
                print(f"Error checking out member: {e}")
                return False
            finally:
                self.db.close()
        return False

    def get_all_attendance(self):
        if self.db.connect():
            try:
                sql = self._read_sql("attendance", "get_all.sql")
                self.db.cursor.execute(sql)
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error getting attendance: {e}")
                return []
            finally:
                self.db.close()
        return []

    def get_attendance_by_class(self, class_id):
        if self.db.connect():
            try:
                sql = self._read_sql("attendance", "get_by_class.sql")
                self.db.cursor.execute(sql, (class_id,))
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error getting class attendance: {e}")
                return []
            finally:
                self.db.close()
        return []

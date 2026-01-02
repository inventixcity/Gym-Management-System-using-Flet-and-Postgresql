from database import Database
import os

class PaymentModel:
    def __init__(self):
        self.db = Database()
        self.sql_path = "sql"

    def _read_sql(self, folder, filename):
        with open(os.path.join(self.sql_path, folder, filename), 'r') as f:
            return f.read()

    def get_all_payments(self):
        if self.db.connect():
            try:
                sql = self._read_sql("payment", "get_all.sql")
                self.db.cursor.execute(sql)
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error getting all payments: {e}")
                return []
            finally:
                self.db.close()
        return []

    def get_payments_by_member(self, member_id):
        if self.db.connect():
            try:
                sql = self._read_sql("payment", "get_by_member.sql")
                self.db.cursor.execute(sql, (member_id,))
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error getting payments by member: {e}")
                return []
            finally:
                self.db.close()
        return []

    def update_payment(self, payment_id, amount, payment_date, method, status, transaction_id):
        if self.db.connect():
            try:
                sql = self._read_sql("payment", "update.sql")
                self.db.cursor.execute(sql, (amount, payment_date, method, status, transaction_id, payment_id))
                self.db.conn.commit()
                return True
            except Exception as e:
                self.db.conn.rollback()
                print(f"Error updating payment: {e}")
                return False
            finally:
                self.db.close()
        return False

    def delete_payment(self, payment_id):
        if self.db.connect():
            try:
                sql = self._read_sql("payment", "delete.sql")
                self.db.cursor.execute(sql, (payment_id,))
                self.db.conn.commit()
                return True
            except Exception as e:
                self.db.conn.rollback()
                print(f"Error deleting payment: {e}")
                return False
            finally:
                self.db.close()
        return False

    def search_payments(self, term):
        if self.db.connect():
            try:
                sql = self._read_sql("payment", "search.sql")
                search_term = f"%{term}%"
                self.db.cursor.execute(sql, (search_term, search_term))
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error searching payments: {e}")
                return []
            finally:
                self.db.close()
        return []

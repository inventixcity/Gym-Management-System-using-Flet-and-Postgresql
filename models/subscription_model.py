from database import Database
import os
from datetime import date
import calendar
import uuid

class SubscriptionModel:
    def __init__(self):
        self.db = Database()
        self.sql_path = "sql"

    def _read_sql(self, folder, filename):
        with open(os.path.join(self.sql_path, folder, filename), 'r') as f:
            return f.read()

    def get_member_subscriptions(self, member_id):
        if self.db.connect():
            try:
                sql = self._read_sql("subscription", "get_by_member.sql")
                self.db.cursor.execute(sql, (member_id,))
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error getting subscriptions: {e}")
                return []
            finally:
                self.db.close()
        return []

    def get_all_subscriptions(self):
        if self.db.connect():
            try:
                sql = self._read_sql("subscription", "get_all.sql")
                self.db.cursor.execute(sql)
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error getting all subscriptions: {e}")
                return []
            finally:
                self.db.close()
        return []

    def update_subscription(self, subscription_id, plan_id, start_date, end_date, payment_mode, auto_renewal, status):
        if self.db.connect():
            try:
                sql = self._read_sql("subscription", "update.sql")
                self.db.cursor.execute(sql, (plan_id, start_date, end_date, payment_mode, auto_renewal, status, subscription_id))
                self.db.conn.commit()
                return True
            except Exception as e:
                self.db.conn.rollback()
                print(f"Error updating subscription: {e}")
                return False
            finally:
                self.db.close()
        return False

    def delete_subscription(self, subscription_id):
        if self.db.connect():
            try:
                sql = self._read_sql("subscription", "delete.sql")
                self.db.cursor.execute(sql, (subscription_id,))
                self.db.conn.commit()
                return True
            except Exception as e:
                self.db.conn.rollback()
                print(f"Error deleting subscription: {e}")
                return False
            finally:
                self.db.close()
        return False

    def search_subscriptions(self, term):
        if self.db.connect():
            try:
                sql = self._read_sql("subscription", "search.sql")
                search_term = f"%{term}%"
                self.db.cursor.execute(sql, (search_term, search_term))
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error searching subscriptions: {e}")
                return []
            finally:
                self.db.close()
        return []

    def create_subscription(self, member_id, plan_id, start_date, payment_method, amount, auto_renewal, transaction_id=None):
        if self.db.connect():
            try:
                # Generate UUID for transaction_id if not provided
                if not transaction_id:
                    transaction_id = str(uuid.uuid4())

                # 1. Get Plan Details
                plan_sql = self._read_sql("membership_plan", "get_by_id.sql")
                self.db.cursor.execute(plan_sql, (plan_id,))
                columns = [desc[0] for desc in self.db.cursor.description]
                plan_row = self.db.cursor.fetchone()
                
                if not plan_row:
                    raise Exception("Membership Plan not found")
                
                plan = dict(zip(columns, plan_row))
                duration_months = plan['duration_months']

                # Calculate End Date
                if isinstance(start_date, str):
                    start_date_obj = date.fromisoformat(start_date)
                else:
                    start_date_obj = start_date

                end_date_obj = self._add_months(start_date_obj, duration_months)

                # 2. Insert Subscription
                sub_sql = self._read_sql("subscription", "insert.sql")
                self.db.cursor.execute(sub_sql, (member_id, plan_id, start_date, end_date_obj, payment_method, auto_renewal))
                subscription_id = self.db.cursor.fetchone()[0]

                # 3. Insert Payment
                pay_sql = self._read_sql("payment", "insert.sql")
                self.db.cursor.execute(pay_sql, (member_id, subscription_id, amount, payment_method, transaction_id))
                payment_id = self.db.cursor.fetchone()[0]

                # 4. Commit Transaction
                self.db.conn.commit()
                return True

            except Exception as e:
                self.db.conn.rollback()
                print(f"Error creating subscription: {e}")
                raise e
            finally:
                self.db.close()
        return False

    def _add_months(self, sourcedate, months):
        month = sourcedate.month - 1 + months
        year = sourcedate.year + month // 12
        month = month % 12 + 1
        day = min(sourcedate.day, calendar.monthrange(year,month)[1])
        return date(year, month, day)

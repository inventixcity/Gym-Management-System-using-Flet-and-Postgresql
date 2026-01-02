from database import Database
import os

class AnalyticsModel:
    def __init__(self):
        self.db = Database()
        self.sql_path = "sql/analytics"

    def _read_sql(self, filename):
        with open(os.path.join(self.sql_path, filename), 'r') as f:
            return f.read()

    def get_revenue_by_branch(self):
        if self.db.connect():
            try:
                # Using View: v_branch_revenue
                sql = "SELECT * FROM v_branch_revenue"
                self.db.cursor.execute(sql)
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error getting revenue stats: {e}")
                return []
            finally:
                self.db.close()
        return []

    def get_members_by_plan(self):
        if self.db.connect():
            try:
                sql = self._read_sql("members_by_plan.sql")
                self.db.cursor.execute(sql)
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error getting plan stats: {e}")
                return []
            finally:
                self.db.close()
        return []

    def get_member_status_distribution(self):
        if self.db.connect():
            try:
                sql = self._read_sql("active_members.sql")
                self.db.cursor.execute(sql)
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error getting status stats: {e}")
                return []
            finally:
                self.db.close()
        return []

    def get_popular_classes(self):
        if self.db.connect():
            try:
                # Using View: v_popular_classes
                sql = "SELECT * FROM v_popular_classes"
                self.db.cursor.execute(sql)
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error getting popular classes: {e}")
                return []
            finally:
                self.db.close()
        return []

    def get_peak_hours(self):
        if self.db.connect():
            try:
                sql = self._read_sql("peak_hours.sql")
                self.db.cursor.execute(sql)
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error getting peak hours: {e}")
                return []
            finally:
                self.db.close()
        return []

    def get_branch_revenue(self):
        with open("sql/analytics/get_branch_revenue.sql", "r") as f:
            sql = f.read()
        if self.db.connect():
            try:
                self.db.cursor.execute(sql)
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error getting branch revenue: {e}")
                return []
            finally:
                self.db.close()

    def get_popular_classes(self):
        with open("sql/analytics/get_popular_classes.sql", "r") as f:
            sql = f.read()
        if self.db.connect():
            try:
                self.db.cursor.execute(sql)
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error getting popular classes: {e}")
                return []
            finally:
                self.db.close()

    def get_upcoming_maintenance(self):
        with open("sql/analytics/get_upcoming_maintenance.sql", "r") as f:
            sql = f.read()
        if self.db.connect():
            try:
                self.db.cursor.execute(sql)
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error getting upcoming maintenance: {e}")
                return []
            finally:
                self.db.close()

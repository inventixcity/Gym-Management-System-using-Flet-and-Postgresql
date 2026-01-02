from database import Database

class MemberModel:
    def __init__(self):
        self.db = Database()

    def create_member(self, branch_id, membership_plan_id, name, gender, phone, email, address, status, discount):
        # Using Procedure: sp_add_member
        with open("sql/member/call_add_member.sql", "r") as f:
            query = f.read()
        if self.db.connect():
            try:
                # Call the procedure
                # Note: In Postgres, we can use CALL for procedures, but if we want the INOUT parameter back easily with psycopg2,
                # we can use callproc or just execute 'CALL sp_add_member(..., %s)'
                # However, callproc might not work perfectly with INOUT in all versions.
                # Let's use a direct SQL call which is robust.
                
                # We pass NULL for the last argument (p_new_id) which is INOUT, and it will be returned.
                self.db.cursor.execute(
                    query,
                    (branch_id, membership_plan_id, name, gender, phone, email, address, status, discount)
                )
                
                # To get the result from an INOUT parameter in a procedure, we might need to fetch.
                # But standard CALL doesn't return a result set like SELECT.
                # Actually, with INOUT, it returns a row.
                result = self.db.cursor.fetchone()
                member_id = result[0] if result else None
                
                self.db.conn.commit()
                return member_id
            except Exception as e:
                print(f"Error creating member: {e}")
                self.db.conn.rollback()
                raise e
            finally:
                self.db.close()

    def get_all_members(self):
        with open("sql/member/get_all.sql", "r") as f:
            query = f.read()
        if self.db.connect():
            try:
                self.db.cursor.execute(query)
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error fetching members: {e}")
                return []
            finally:
                self.db.close()

    def get_members_by_branch(self, branch_id):
        with open("sql/member/get_by_branch.sql", "r") as f:
            query = f.read()
        if self.db.connect():
            try:
                self.db.cursor.execute(query, (branch_id,))
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error fetching branch members: {e}")
                return []
            finally:
                self.db.close()

    def search_members(self, search_term):
        with open("sql/member/search.sql", "r") as f:
            query = f.read()
        if self.db.connect():
            try:
                search_pattern = f"%{search_term}%"
                self.db.cursor.execute(query, (search_pattern, search_pattern, search_pattern))
                columns = [desc[0] for desc in self.db.cursor.description]
                results = [dict(zip(columns, row)) for row in self.db.cursor.fetchall()]
                return results
            except Exception as e:
                print(f"Error searching members: {e}")
                return []
            finally:
                self.db.close()


    def update_member(self, member_id, branch_id, membership_plan_id, name, gender, phone, email, address, status, discount):
        with open("sql/member/update.sql", "r") as f:
            query = f.read()
        params = (branch_id, membership_plan_id, name, gender, phone, email, address, status, discount, member_id)
        if self.db.connect():
            try:
                self.db.cursor.execute(query, params)
                self.db.conn.commit()
                return True
            except Exception as e:
                print(f"Error updating member: {e}")
                self.db.conn.rollback()
                raise e
            finally:
                self.db.close()

    def delete_member(self, member_id):
        with open("sql/member/delete.sql", "r") as f:
            query = f.read()
        if self.db.connect():
            try:
                self.db.cursor.execute(query, (member_id,))
                self.db.conn.commit()
                return True
            except Exception as e:
                print(f"Error deleting member: {e}")
                self.db.conn.rollback()
                return False
            finally:
                self.db.close()

    def delete_member(self, member_id):
        with open("sql/member/delete.sql", "r") as f:
            query = f.read()
        if self.db.connect():
            try:
                self.db.cursor.execute(query, (member_id,))
                self.db.conn.commit()
                return True
            except Exception as e:
                print(f"Error deleting member: {e}")
                self.db.conn.rollback()
                return False
            finally:
                self.db.close()

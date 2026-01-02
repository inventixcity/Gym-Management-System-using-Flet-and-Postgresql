import psycopg2
from psycopg2 import pool
from config import DB_HOST, DB_NAME, DB_USER, DB_PASS, DB_PORT

# Global Connection Pool
connection_pool = None

def get_pool():
    global connection_pool
    if connection_pool is None:
        try:
            connection_pool = psycopg2.pool.SimpleConnectionPool(
                1, 20,
                user=DB_USER,
                password=DB_PASS,
                host=DB_HOST,
                port=DB_PORT,
                database=DB_NAME
            )
            print("Connection pool created successfully")
        except (Exception, psycopg2.DatabaseError) as error:
            print("Error while creating connection pool", error)
    return connection_pool

class Database:
    def __init__(self):
        self.conn = None
        self.cursor = None
        self.from_pool = False

    def connect(self, user=DB_USER, password=DB_PASS):
        """Establish a connection to the PostgreSQL database."""
        # Try to use pool if using default credentials
        if user == DB_USER and password == DB_PASS:
            try:
                mypool = get_pool()
                if mypool:
                    self.conn = mypool.getconn()
                    self.cursor = self.conn.cursor()
                    self.from_pool = True
                    return True
            except Exception as e:
                print(f"Error getting connection from pool: {e}")
        
        try:
            self.conn = psycopg2.connect(
                host=DB_HOST,
                database=DB_NAME,
                user=user,
                password=password,
                port=DB_PORT
            )
            self.cursor = self.conn.cursor()
            self.from_pool = False
            print(f"Database connection established successfully as {user} (New Connection).")
            return True
        except Exception as e:
            print(f"Error connecting to database: {e}")
            return False

    def close(self):
        """Close the database connection."""
        if self.cursor:
            self.cursor.close()
        
        if self.conn:
            if self.from_pool:
                try:
                    get_pool().putconn(self.conn)
                except Exception as e:
                    print(f"Error returning to pool: {e}")
                    try: self.conn.close() 
                    except: pass
            else:
                self.conn.close()
                print("Database connection closed.")
            
            self.conn = None
            self.from_pool = False

    def get_version(self):
        """Test the connection by retrieving the PostgreSQL version."""
        if self.connect():
            try:
                self.cursor.execute("SELECT version();")
                db_version = self.cursor.fetchone()
                print(f"PostgreSQL database version: {db_version}")
                return db_version
            except (Exception, psycopg2.DatabaseError) as error:
                print(f"Error executing query: {error}")
            finally:
                self.close()
        return None

if __name__ == "__main__":
    db = Database()
    db.get_version()

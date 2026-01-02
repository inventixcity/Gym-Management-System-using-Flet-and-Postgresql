import sys
import os
from database import Database

def execute_sql(query, params=None):
    db = Database()
    if db.connect():
        try:
            if params:
                print(f"With parameters: {params}")
            print("-" * 40)
            
            db.cursor.execute(query, params)
            
            if db.cursor.description:
                columns = [desc[0] for desc in db.cursor.description]
                rows = db.cursor.fetchall()
                
                if not rows:
                    print("No results found.")
                    return

                # Calculate column widths
                widths = [len(c) for c in columns]
                for row in rows:
                    for i, val in enumerate(row):
                        widths[i] = max(widths[i], len(str(val)))
                
                # Print header
                header = " | ".join(f"{col:<{widths[i]}}" for i, col in enumerate(columns))
                print(header)
                print("-" * len(header))
                
                # Print rows
                for row in rows:
                    print(" | ".join(f"{str(val):<{widths[i]}}" for i, val in enumerate(row)))
                
                print(f"\n({len(rows)} rows)")
            else:
                print("Query executed successfully (No output).")
                db.conn.commit()
                
        except Exception as e:
            print(f"Error executing query: {e}")
            db.conn.rollback()
        finally:
            db.close()
    else:
        print("Failed to connect to database.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage:")
        print("  File:   python run_query.py <path_to_sql_file> [param1] ...")
        print("  String: python run_query.py -c \"SELECT * FROM ...\" [param1] ...")
        sys.exit(1)
    
    arg1 = sys.argv[1]
    
    if arg1 == '-c':
        if len(sys.argv) < 3:
            print("Error: Missing query string after -c")
            sys.exit(1)
        query = sys.argv[2]
        params = tuple(sys.argv[3:]) if len(sys.argv) > 3 else None
        print(f"Executing custom query...")
        execute_sql(query, params)
    else:
        file_path = arg1
        if not os.path.exists(file_path):
            print(f"Error: File '{file_path}' not found.")
            sys.exit(1)
        
        with open(file_path, 'r') as f:
            query = f.read()
            
        params = tuple(sys.argv[2:]) if len(sys.argv) > 2 else None
        print(f"Executing query from: {file_path}")
        execute_sql(query, params)

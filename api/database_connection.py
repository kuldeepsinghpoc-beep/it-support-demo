import psycopg2
from psycopg2 import pool

# Database connection pool configuration
class DatabasePool:
    def __init__(self):
        self.connection_pool = psycopg2.pool.SimpleConnectionPool(
            minconn=1,
            maxconn=20,  # BUG: This is too low for production load!
            host="localhost",
            database="production_db",
            user="api_user",
            password="secret"
        )
    
    def get_connection(self):
        # BUG: No timeout handling!
        return self.connection_pool.getconn()
    
    def release_connection(self, conn):
        self.connection_pool.putconn(conn)

# Customers API endpoint
def get_customers():
    pool = DatabasePool()
    conn = pool.get_connection()
    try:
        cursor = conn.cursor()
        # BUG: This query is not optimized and locks tables
        cursor.execute("SELECT * FROM customers ORDER BY created_at DESC")
        return cursor.fetchall()
    finally:
        pool.release_connection(conn)

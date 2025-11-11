"""
Database Connection Pool Manager
Handles PostgreSQL connections for the API layer
"""
import psycopg2
from psyopg2 import pool

class DatabasePool:
    """Manages database connection pool"""
    
    def __init__(self):
        # BUG: maxconn=20 is too low for production load!
        # This causes connection pool exhaustion
        self.connection_pool = psycopg2.pool.SimpleConnectionPool(
            minconn=1,
            maxconn=20,  # ⚠️ ISSUE: Should be 100+ for production
            host="localhost",
            database="production_db",
            user="api_user",
            password="secret"
        )
    
    def get_connection(self):
        # BUG: No timeout handling!
        # Hangs indefinitely if pool is exhausted
        return self.connection_pool.getconn()
    
    def release_connection(self, conn):
        self.connection_pool.putconn(conn)

def get_customers():
    """API endpoint to fetch customer list"""
    pool = DatabasePool()
    conn = pool.get_connection()
    try:
        cursor = conn.cursor()
        # BUG: Unoptimized query causes table locks
        cursor.execute("SELECT * FROM customers ORDER BY created_at DESC")
        return cursor.fetchall()
    finally:
        pool.release_connection(conn)

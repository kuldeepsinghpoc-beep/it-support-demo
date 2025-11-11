"""
Database connection pool configuration
FIXED: Increased connection pool size and added timeout handling
"""
import psycopg2
from psycopg2 import pool

class DatabasePool:
    def __init__(self):
        try:
            # FIXED: Increased from 20 to 100 connections to handle production load
            # FIXED: Changed to ThreadedConnectionPool for better concurrency
            # FIXED: Added connect_timeout parameter
            self.connection_pool = psycopg2.pool.ThreadedConnectionPool(
                minconn=10,
                maxconn=100,  # Previously: 20 (too low for production)
                user="app_user",
                password="secure_password",
                host="db.production.internal",
                port="5432",
                database="main_db",
                connect_timeout=5  # NEW: 5 second timeout to prevent hanging
            )
            print("✅ Connection pool created successfully (max 100 connections)")
        except (Exception, psycopg2.DatabaseError) as error:
            print(f"❌ Error while connecting to PostgreSQL: {error}")
            raise

    def get_connection(self):
        """Get connection from pool with timeout"""
        try:
            conn = self.connection_pool.getconn()
            if conn:
                return conn
        except pool.PoolError as e:
            print(f"⚠️  Connection pool exhausted: {e}")
            raise
        except Exception as e:
            print(f"❌ Failed to get connection: {e}")
            raise

    def return_connection(self, conn):
        """Return connection to pool"""
        if conn:
            self.connection_pool.putconn(conn)

    def close_all_connections(self):
        """Close all connections in pool"""
        self.connection_pool.closeall()
        print("🔒 All database connections closed")

# Global pool instance
db_pool = DatabasePool()

import os
import sys
from sqlalchemy import create_engine
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class DatabaseConnection:
    """Handles MySQL database connections"""
    
    def __init__(self):
        self.host = os.getenv('MYSQL_HOST', 'localhost')
        self.port = os.getenv('MYSQL_PORT', '3306')
        self.user = os.getenv('MYSQL_USER', 'root')
        self.password = os.getenv('MYSQL_PASSWORD')
        self.database = os.getenv('MYSQL_DATABASE', 'college_db')
    
    def get_sqlalchemy_engine(self):
        """Get SQLAlchemy engine for LangChain"""
        try:
            connection_string = (
                f"mysql+pymysql://{self.user}:{self.password}"
                f"@{self.host}:{self.port}/{self.database}"
            )
            engine = create_engine(connection_string)
            return engine
        except Exception as e:
            print(f"❌ SQLAlchemy Engine Error: {e}")
            return None
    
    def test_connection(self):
        """Test if database connection works"""
        try:
            engine = self.get_sqlalchemy_engine()
            if engine:
                with engine.connect() as connection:
                    print("✅ Database connection successful!")
                    print(f"📊 Connected to database: {self.database}")
                    return True
            else:
                print("❌ Database connection failed!")
                return False
        except Exception as e:
            print("❌ Database connection failed!")
            print(f"Error: {e}")
            print("Please check:")
            print("  1. MySQL service is running")
            print("  2. Password in .env file is correct")
            print("  3. Database 'college_db' exists")
            return False

# Test function
if __name__ == "__main__":
    print("="*60)
    print("🧪 Testing Database Connection")
    print("="*60 + "\n")
    
    db = DatabaseConnection()
    db.test_connection()
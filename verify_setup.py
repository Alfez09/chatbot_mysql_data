import os
import sys

# Add project root to Python path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

print("Step 1: Importing basic modules...")
try:
    import os
    import sys
    import google.generativeai as genai
    print("✅ Basic imports successful")
except Exception as e:
    print(f"❌ Error: {e}")
    sys.exit(1)

print("\nStep 2: Importing dotenv and loading...")
try:
    from dotenv import load_dotenv
    load_dotenv()
    print("✅ dotenv loaded")
except Exception as e:
    print(f"❌ Error: {e}")
    sys.exit(1)

print("\nStep 3: Importing langchain_community...")
try:
    from langchain_community.utilities import SQLDatabase
    print("✅ langchain_community imported")
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\nStep 4: Importing database connection...")
try:
    from database.connection import DatabaseConnection
    print("✅ DatabaseConnection imported")
except Exception as e:
    print(f"❌ Error: {e}")
    sys.exit(1)

print("\n✅✅✅ All imports successful!")
print("Now testing database connection...")

db_conn = DatabaseConnection()
result = db_conn.test_connection()

if result:
    print("\n✅ Database is ready!")
    print("Application is READY TO RUN ✅")
else:
    print("\n❌ Database connection failed")
    sys.exit(1)

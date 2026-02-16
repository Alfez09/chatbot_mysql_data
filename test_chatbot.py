import os
import sys

# Add to path
project_root = os.path.dirname(os.path.abspath(__file__))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

print("Step 1: Testing imports...")
try:
    from database.connection import DatabaseConnection
    print("✅ database.connection imported")
except Exception as e:
    print(f"❌ Failed to import database.connection: {e}")
    sys.exit(1)

try:
    import google.generativeai as genai
    print("✅ google.generativeai imported")
except Exception as e:
    print(f"❌ Failed to import google.generativeai: {e}")
    sys.exit(1)

try:
    from langchain_community.utilities import SQLDatabase
    print("✅ langchain_community.utilities imported")
except Exception as e:
    print(f"❌ Failed to import langchain_community.utilities: {e}")
    sys.exit(1)

print("\nStep 2: Testing database connection...")
db_conn = DatabaseConnection()
engine = db_conn.get_sqlalchemy_engine()
print(f"✅ Engine created: {type(engine)}")

print("\nStep 3: Testing SQLDatabase...")
db = SQLDatabase(engine, sample_rows_in_table_info=3)
print(f"✅ SQLDatabase created successfully")

print("\nStep 4: Testing Google API configuration...")
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv('GOOGLE_API_KEY')
print(f"✅ API Key found: {api_key[:20]}...")

print("\nStep 5: Testing genai configuration...")
genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-1.5-flash')
print(f"✅ Model configured: {type(model)}")

print("\n✅✅✅ All tests passed!")

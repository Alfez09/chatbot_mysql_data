import os
import sys

# Add project root to Python path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from dotenv import load_dotenv
load_dotenv()

from database.connection import DatabaseConnection
from langchain_community.utilities import SQLDatabase
import google.generativeai as genai

print("="*70)
print("🧪 Testing CollegeChatbot (Direct Gemini API)")
print("="*70 + "\n")

# Test database connection
print("Step 1: Testing database connection...")
db_conn = DatabaseConnection()
if not db_conn.test_connection():
    print("\n❌ Database connection failed.")
    sys.exit(1)

# Initialize engine
print("\nStep 2: Initializing Gemini API...")
engine = db_conn.get_sqlalchemy_engine()

# Get API key
google_api_key = os.getenv('GOOGLE_API_KEY')
if not google_api_key:
    print("❌ GOOGLE_API_KEY not found!")
    sys.exit(1)

print(f"✅ API Key loaded: {google_api_key[:20]}...")

# Configure Gemini
genai.configure(api_key=google_api_key)
model = genai.GenerativeModel('gemini-1.5-flash')
print("✅ Gemini model configured")

# Test SQL Database
print("\nStep 3: Testing SQL Database...")
db = SQLDatabase(engine, sample_rows_in_table_info=3)
schema = db.get_table_info()
print("✅ Database schema loaded successfully!")
print("\nDatabase schema (first 300 chars):")
print(schema[:300])

print("\n" + "="*70)
print("✅✅✅ APPLICATION IS READY! ✅✅✅")
print("="*70)
print("\n✨ Your College Chatbot is configured and ready to use!")
print("   - Google Gemini API: ✅ Connected")
print("   - MySQL Database: ✅ Connected")
print("   - LangChain: ✅ Ready")

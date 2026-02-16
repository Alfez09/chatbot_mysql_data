import sys
import os
import traceback

# Add project root
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

print("Attempting to import sql_agent with detailed error tracking...")

try:
    print("\n1. Importing os and sys...")
    import os
    import sys
    import google.generativeai as genai
    print("   ✅ Imported")
    
    print("\n2. Adding project root...")
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if project_root not in sys.path:
        sys.path.insert(0, project_root)
    print(f"   ✅ Project root: {project_root}")
    
    print("\n3. Importing dotenv...")
    from dotenv import load_dotenv
    print("   ✅ Imported")
    
    print("\n4. Importing langchain_community...")
    from langchain_community.utilities import SQLDatabase
    print("   ✅ Imported")
    
    print("\n5. Loading .env...")
    load_dotenv()
    print("   ✅ Loaded")
    
    print("\n6. Defining CollegeChatbot class...")
    class CollegeChatbot:
        """RAG-based SQL chatbot using Google Gemini Direct API"""
        
        def __init__(self, db_engine):
            """Initialize chatbot with database engine"""
            
            # Get Google API key
            self.google_api_key = os.getenv('GOOGLE_API_KEY')
            
            if not self.google_api_key:
                raise ValueError("❌ GOOGLE_API_KEY not found in .env file!")
            
            print("🤖 Initializing Google Gemini 1.5 Flash (Direct API)...")
            
            # Configure Gemini with direct API
            genai.configure(api_key=self.google_api_key)
            
            # Initialize model - using gemini-1.5-flash
            self.model = genai.GenerativeModel(
                'gemini-1.5-flash',
                generation_config={
                    'temperature': 0.1,
                    'top_p': 0.95,
                    'top_k': 40,
                    'max_output_tokens': 2048,
                }
            )
            
            print("🗄️ Connecting to MySQL database...")
            self.db = SQLDatabase(db_engine, sample_rows_in_table_info=3)
            
            print("✅ Chatbot initialized with Direct API successfully!\n")
        
        def query(self, user_question):
            """Process user's natural language query"""
            return "Query method works"
    
    print("   ✅ Class defined successfully")
    
    print("\n✅✅✅ All imports and class definitions successful!")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    traceback.print_exc()

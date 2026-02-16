import os
import sys
import time

# Add project root to Python path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from dotenv import load_dotenv
load_dotenv()

from database.connection import DatabaseConnection
from langchain_community.utilities import SQLDatabase
import google.generativeai as genai

def print_demo_header(title):
    """Print a formatted header for demo sections"""
    print("\n" + "="*80)
    print(f"  {title}")
    print("="*80 + "\n")

def print_section(text):
    """Print a formatted section"""
    print("\n" + "-"*80)
    print(f"  {text}")
    print("-"*80)

def demo():
    """Run the College Chatbot Demo"""
    
    print_demo_header("🎓 COLLEGE CHATBOT - DEMO")
    
    # Step 1: Initialize
    print("📦 Initializing Chatbot Systems...\n")
    
    print("  1️⃣  Connecting to Database...")
    db_conn = DatabaseConnection()
    if not db_conn.test_connection():
        print("     ❌ Database connection failed!")
        return
    print("     ✅ MySQL Database Connected")
    
    print("  2️⃣  Loading Google Gemini API...")
    google_api_key = os.getenv('GOOGLE_API_KEY')
    if not google_api_key:
        print("     ❌ API Key not found!")
        return
    genai.configure(api_key=google_api_key)
    model = genai.GenerativeModel('gemini-2.5-flash')
    print("     ✅ Google Gemini API Ready")
    
    print("  3️⃣  Setting up SQL Database...")
    engine = db_conn.get_sqlalchemy_engine()
    db = SQLDatabase(engine, sample_rows_in_table_info=3)
    print("     ✅ SQL Database Ready")
    
    print("\n" + "✅"*20)
    print("\n✨ ALL SYSTEMS INITIALIZED ✨\n")
    time.sleep(1)
    
    # Demo Queries
    demo_queries = [
        {
            "category": "👥 STUDENT PERFORMANCE",
            "query": "Show me students with marks below 40",
            "description": "Find struggling students"
        },
        {
            "category": "🏆 TOP PERFORMERS",
            "query": "Show top 5 students by marks",
            "description": "Identify top students"
        },
        {
            "category": "📚 COURSE ANALYSIS",
            "query": "How many students are in each course?",
            "description": "Course enrollment statistics"
        },
        {
            "category": "🎯 DEPARTMENT STATS",
            "query": "What is the average marks per department?",
            "description": "Department performance analysis"
        },
    ]
    
    # Run demo queries
    for i, demo_item in enumerate(demo_queries, 1):
        print_demo_header(f"DEMO {i}: {demo_item['category']}")
        
        print(f"📝 Query: \"{demo_item['query']}\"")
        print(f"📌 Purpose: {demo_item['description']}\n")
        
        # Get schema for SQL generation
        schema_info = db.get_table_info()
        
        # Generate SQL
        sql_prompt = f"""You are a SQL expert. Generate a MySQL query to answer this question.

DATABASE SCHEMA:
{schema_info}

USER QUESTION: {demo_item['query']}

Generate ONLY the SQL query, no explanation:"""
        
        print("⚙️  Generating SQL Query...\n")
        sql_response = model.generate_content(sql_prompt)
        sql_query = sql_response.text.strip()
        
        # Clean SQL
        sql_query = sql_query.replace('```sql', '').replace('```', '').strip()
        if 'SELECT' in sql_query.upper():
            sql_query = sql_query[sql_query.upper().find('SELECT'):]
        if ';' in sql_query:
            sql_query = sql_query[:sql_query.find(';')+1]
        
        print(f"📋 Generated SQL:\n   {sql_query}\n")
        
        # Execute query
        print("⚡ Executing Query...\n")
        try:
            result = db.run(sql_query)
            print(f"📊 Query Results:\n{result}\n")
        except Exception as e:
            print(f"❌ Query Error: {str(e)}\n")
            result = "Error executing query"
        
        # Format response
        print("🤖 AI Formatting Response...\n")
        format_prompt = f"""Format this SQL query result into a clear, human-readable answer.

USER QUESTION: {demo_item['query']}
QUERY RESULTS:
{result}

Provide a brief, formatted answer with key insights."""
        
        format_response = model.generate_content(format_prompt)
        final_answer = format_response.text
        
        print(f"✨ CHATBOT RESPONSE:\n")
        print(f"{final_answer}\n")
        
        print("✅ Demo query completed!")
        time.sleep(1)
    
    # Summary
    print_demo_header("📊 DEMO SUMMARY")
    
    print("✨ You've seen the College Chatbot in action!\n")
    print("Key Features Demonstrated:")
    print("  ✅ Natural Language Question Processing")
    print("  ✅ SQL Query Generation from Questions")
    print("  ✅ Database Query Execution")
    print("  ✅ AI-Powered Response Formatting\n")
    
    print("="*80)
    print("\n🎉 READY TO USE THE FULL APPLICATION?\n")
    print("Run: python rag/sql_agent.py\n")
    print("="*80)

if __name__ == "__main__":
    try:
        demo()
    except Exception as e:
        print(f"\n❌ Demo Error: {e}")
        import traceback
        traceback.print_exc()

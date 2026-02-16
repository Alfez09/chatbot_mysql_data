import streamlit as st
import os
import sys

# Add project root
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from dotenv import load_dotenv
load_dotenv()

import google.generativeai as genai
from langchain_community.utilities import SQLDatabase
from database.connection import DatabaseConnection

# Page config
st.set_page_config(
    page_title="🎓 College Chatbot",
    page_icon="🎓",
    layout="wide"
)

# Title
st.markdown("# 🎓 College Database Chatbot")
st.markdown("Ask questions about your college database in plain English")

# Initialize session state
if "sql_query" not in st.session_state:
    st.session_state.sql_query = None
if "results" not in st.session_state:
    st.session_state.results = None
if "formatted_response" not in st.session_state:
    st.session_state.formatted_response = None

# Initialize chatbot
@st.cache_resource
def init_chatbot():
    try:
        # Database
        db_conn = DatabaseConnection()
        engine = db_conn.get_sqlalchemy_engine()
        db = SQLDatabase(engine, sample_rows_in_table_info=3)
        
        # API
        api_key = os.getenv('GOOGLE_API_KEY')
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        return db, model
    except Exception as e:
        st.error(f"❌ Error: {str(e)}")
        return None, None

db, model = init_chatbot()

if db is None:
    st.stop()

# Sidebar with samples
with st.sidebar:
    st.markdown("### 📝 Sample Questions")
    samples = [
        "Show me students with marks below 40",
        "Show top 5 students by marks",
        "How many students in each course?",
        "What is the average marks per department?",
    ]
    for sample in samples:
        if st.button(sample, key=sample):
            st.session_state["question"] = sample
            st.rerun()

# Main content
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.markdown("### ❓ Your Question")
    
    user_question = st.text_area(
        "Ask in plain English:",
        value=st.session_state.get("question", ""),
        height=120,
        key="question"
    )
    
    btn_col1, btn_col2 = st.columns(2)
    
    with btn_col1:
        if st.button("🔍 Generate SQL", type="primary", use_container_width=True):
            if user_question:
                with st.spinner("⚙️ Generating SQL..."):
                    try:
                        schema = db.get_table_info()
                        prompt = f"""Generate a MySQL query for this question. Only SQL, no explanation.

DATABASE SCHEMA:
{schema}

QUESTION: {user_question}

SQL QUERY:"""
                        response = model.generate_content(prompt)
                        sql = response.text.strip()
                        sql = sql.replace('```sql', '').replace('```', '').strip()
                        if 'SELECT' in sql.upper():
                            sql = sql[sql.upper().find('SELECT'):]
                        if ';' in sql:
                            sql = sql[:sql.find(';')+1]
                        
                        st.session_state.sql_query = sql
                        st.success("✅ SQL Generated!")
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
            else:
                st.warning("Please enter a question")
    
    with btn_col2:
        if st.button("🔄 Clear", use_container_width=True):
            st.session_state.sql_query = None
            st.session_state.results = None
            st.session_state.formatted_response = None
            st.rerun()
    
    if st.session_state.sql_query:
        st.markdown("### 📋 Generated SQL")
        st.code(st.session_state.sql_query, language="sql")
        
        if st.button("⚡ Execute Query", type="primary", use_container_width=True):
            with st.spinner("⏳ Running query..."):
                try:
                    results = db.run(st.session_state.sql_query)
                    st.session_state.results = results
                    
                    # Format response
                    with st.spinner("🤖 Formatting..."):
                        format_prompt = f"""Format this result nicely.

QUESTION: {user_question}
RESULTS: {results}

Answer:"""
                        fmt_response = model.generate_content(format_prompt)
                        st.session_state.formatted_response = fmt_response.text
                    
                    st.success("✅ Done!")
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")

with col2:
    st.markdown("### 📊 Results")
    
    if st.session_state.results:
        st.markdown("#### Raw Results:")
        st.text(st.session_state.results)
        
        st.divider()
        
        st.markdown("#### 🤖 AI Response:")
        st.markdown(st.session_state.formatted_response)
    else:
        st.info("📌 Results will appear here")

# Footer
st.divider()
st.markdown("<div style='text-align: center; color: gray;'>College Chatbot v1.0 | Powered by Gemini AI</div>", unsafe_allow_html=True)

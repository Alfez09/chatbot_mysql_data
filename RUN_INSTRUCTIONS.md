# 🚀 College Chatbot - Complete Running Guide

## Prerequisites Check ✅
All dependencies are installed:
- ✅ Google Generative AI
- ✅ LangChain Community
- ✅ MySQL/PyMySQL
- ✅ SQLAlchemy
- ✅ Python-dotenv

## Method 1: Run from Command Line (Recommended)

### Step 1: Open Terminal
```powershell
# Navigate to your project directory
cd c:\Users\ASUS\OneDrive\Desktop\assisement
```

### Step 2: Activate Virtual Environment (Optional but recommended)
```powershell
# Activate venv
.venv\Scripts\Activate.ps1

# You'll see: (.venv) in your prompt
```

### Step 3: Run the Application
```powershell
python rag/sql_agent.py
```

### Step 4: What to Expect
The chatbot will output:
```
======================================================================
🧪 Testing CollegeChatbot (Direct Gemini API)
======================================================================

✅ Database connection successful!
✅ Chatbot initialized successfully!

TEST QUERY: Show me students with marks below 40
======================================================================
[AI will generate SQL query and provide results]
```

---

## Method 2: Run Test Script First (To Verify Setup)

### Step 1: Run Verification
```powershell
cd c:\Users\ASUS\OneDrive\Desktop\assisement
python verify_setup.py
```

### Step 2: Run Test Application
```powershell
python test_app.py
```

Expected output: ✅✅✅ APPLICATION IS READY!

### Step 3: Run Main Application
```powershell
python rag/sql_agent.py
```

---

## Method 3: Run Interactively in Python

### Step 1: Start Python Interactive Shell
```powershell
cd c:\Users\ASUS\OneDrive\Desktop\assisement
python
```

### Step 2: Import and Use Chatbot
```python
from rag.sql_agent import CollegeChatbot
from database.connection import DatabaseConnection

# Initialize
db = DatabaseConnection()
engine = db.get_sqlalchemy_engine()
chatbot = CollegeChatbot(engine)

# Ask a question
response = chatbot.query("Show top 5 students by marks")
print(response)

# Try other queries
response = chatbot.query("Which course has most students?")
print(response)

# Exit
exit()
```

---

## Sample Queries You Can Try

1. **Students with low marks:**
   ```
   "Show me students with marks below 40"
   ```

2. **Top performers:**
   ```
   "Show top 5 students by marks"
   ```

3. **Course information:**
   ```
   "How many students are enrolled in each course?"
   ```

4. **Department analysis:**
   ```
   "Which department has the highest average marks?"
   ```

5. **Attendance:**
   ```
   "Show students with low attendance"
   ```

---

## Troubleshooting

### ❌ If you get "ModuleNotFoundError"
```powershell
pip install langchain-community pymysql sqlalchemy google-generativeai
```

### ❌ If database connection fails
```powershell
# Make sure XAMPP MySQL is running
# Check .env file has correct details
python database/connection.py
```

### ❌ If API key error
```powershell
# Verify .env file has GOOGLE_API_KEY
python test_env.py
```

---

## File Structure Reference

```
assisement/
├── app.py
├── test_env.py
├── test_app.py
├── verify_setup.py
├── .env (contains API keys)
├── database/
│   ├── connection.py
│   └── __init__.py
├── rag/
│   ├── sql_agent.py (MAIN APPLICATION)
│   └── __init__.py
└── utils/
    ├── helpers.py
    └── __init__.py
```

---

## Quick Start (One Command)

```powershell
cd c:\Users\ASUS\OneDrive\Desktop\assisement && python rag/sql_agent.py
```

---

## ✅ You're All Set!

Your application is ready to run. Just follow the commands above! 🎉

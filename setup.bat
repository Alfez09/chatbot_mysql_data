@echo off
REM Setup script for College Chatbot - Local Installation

echo.
echo ===============================================
echo  College Chatbot - Local Setup
echo ===============================================
echo.

cd /d c:\Users\ASUS\assisement_local

echo 📦 Creating virtual environment...
python -m venv .venv_new

echo ✅ Virtual environment created
echo.

echo 📥 Activating virtual environment...
call .\.venv_new\Scripts\activate.bat

echo ✅ Virtual environment activated
echo.

echo 📦 Installing packages...
pip install --upgrade pip setuptools wheel
pip install google-generativeai
pip install langchain-community
pip install streamlit
pip install sqlalchemy
pip install pymysql
pip install python-dotenv

echo.
echo ✅ All packages installed!
echo.

echo 🧪 Testing imports...
python -c "from langchain_community.utilities import SQLDatabase; import streamlit; import google.generativeai; print('✅ All imports working!')"

echo.
echo ===============================================
echo ✅ Setup Complete!
echo ===============================================
echo.
echo To run the app, use:
echo   cd c:\Users\ASUS\assisement_local
echo   streamlit run app_streamlit.py
echo.
pause

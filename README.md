# RAG-Based Chatbot with MySQL

A powerful conversational chatbot that uses **Retrieval-Augmented Generation (RAG)** to query MySQL databases in plain English. Built with Google Gemini 2.5 Flash AI, LangChain, and Streamlit.

## 🎯 Features

- **Natural Language Queries**: Ask questions about your database in plain English
- **AI-Generated SQL**: Uses Google Gemini 2.5 Flash to intelligently generate SQL queries
- **Beautiful Web UI**: Clean, intuitive Streamlit interface with real-time results
- **Database Agnostic**: Works with any MySQL database
- **Sample Questions**: Pre-built example queries for quick testing
- **Formatted Results**: AI-powered response formatting for better readability

## 🛠️ Technology Stack

- **Frontend**: Streamlit 1.54.0 (Python web framework)
- **AI Model**: Google Gemini 2.5 Flash (Google AI API)
- **NLP Framework**: LangChain Community 0.4.1 (RAG orchestration)
- **Database**: MySQL 5.7+ with SQLAlchemy ORM
- **Language**: Python 3.12+

## 📋 Prerequisites

- **Python 3.12+** installed
- **MySQL 5.7+** running (e.g., XAMPP, Docker, AWS RDS)
- **Google Gemini API Key** ([Get one free](https://ai.google.dev))

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/rag-based-chatbot-mysql.git
cd rag-based-chatbot-mysql
```

### 2. Create Virtual Environment
```bash
python -m venv .venv_new
.venv_new\Scripts\Activate.ps1  # Windows
# or
source .venv_new/bin/activate   # macOS/Linux
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
Create a `.env` file in the project root:
```env
GOOGLE_API_KEY=your-google-api-key-here

MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=your-mysql-password
MYSQL_DATABASE=your-database-name
```

### 5. Run the App
```bash
streamlit run app_streamlit.py
```

The app will open at `http://localhost:8501`

## 📁 Project Structure

```
rag-based-chatbot-mysql/
├── app_streamlit.py          # Main Streamlit application
├── database/
│   ├── connection.py         # MySQL connection handler
│   └── __init__.py
├── rag/
│   ├── sql_agent.py          # AI SQL generation & execution
│   └── __init__.py
├── utils/
│   ├── helpers.py            # Utility functions
│   └── __init__.py
├── .env                       # Environment variables (GITIGNORED)
├── requirements.txt           # Python dependencies
└── README.md
```

## 💡 How It Works

1. **User Input**: User types a natural language question (e.g., "Show me all students with marks below 40")
2. **SQL Generation**: Google Gemini AI analyzes the question, database schema, and generates SQL
3. **Query Execution**: LangChain executes the SQL against the MySQL database
4. **Response Formatting**: AI formats the results into a readable, conversational response
5. **Display**: Results shown in the Streamlit UI with beautiful formatting

## 📝 Example Queries

- "Show me all students"
- "List students with marks below 40"
- "How many students are in Computer Science?"
- "What's the average age of students?"
- "Show me the top performer in each department"

## 🔧 Configuration

### Database Selection
Edit `database/connection.py` to change connection parameters or add database support.

### AI Model Settings
Edit `rag/sql_agent.py` to:
- Change the AI model (e.g., `gemini-2.0-pro`)
- Adjust prompt templates
- Configure response formatting

### UI Customization
Edit `app_streamlit.py` to:
- Change app colors and theme
- Add/modify sample questions
- Customize layout

## 🐛 Troubleshooting

### "ModuleNotFoundError: No module named 'langchain_community'"
```bash
pip install langchain-community
```

### "MySQL connection failed"
- Ensure MySQL is running
- Check credentials in `.env`
- Verify database exists

### "Google API Error"
- Verify `GOOGLE_API_KEY` is correct in `.env`
- Check API is enabled in Google Cloud Console

## 📦 Dependencies

See `requirements.txt` for complete list. Main packages:
- `streamlit` - Web UI
- `google-generativeai` - Google Gemini API
- `langchain-community` - RAG orchestration
- `sqlalchemy` - ORM
- `pymysql` - MySQL driver
- `python-dotenv` - Environment management

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## ⚠️ Important Notes

- **Never commit `.env`** - It contains sensitive credentials
- **Virtual environment in `.venv_new`** should NOT be synced to cloud storage (OneDrive, Google Drive, etc.)
- **API Keys**: Keep your Google API key secure; never share it
- **Database Credentials**: Store securely in `.env` only

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

## 🎓 Use Cases

- Educational database exploration
- College information systems
- Data analysis tools
- Business intelligence interfaces
- Database administration assistants

## 📞 Support

For issues, questions, or suggestions:
1. Check existing GitHub issues
2. Create a new issue with detailed description
3. Include error messages and `.env` configuration (without sensitive data)

## 🚀 Future Enhancements

- [ ] Multi-language support
- [ ] Advanced query optimization
- [ ] Query history and analytics
- [ ] User authentication
- [ ] Export results to CSV/Excel
- [ ] Query caching for performance
- [ ] Support for PostgreSQL, SQL Server, etc.

---

**Made with ❤️ using Gemini AI and Open Source Tools**

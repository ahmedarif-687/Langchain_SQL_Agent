# 🎧 Text-to-SQL Agent with Chinook Database

A powerful Streamlit application that allows users to query the Chinook music database using natural language. Built with LangChain and SQLAlchemy, this AI agent translates English questions into SQL queries, executes them safely, and provides clear explanations with data previews.

## ✨ Features

- **🤖 AI-Powered SQL Generation**: Convert natural language questions to SQL queries using Google Gemini
- **🔒 Safe Execution**: Read-only queries with automatic row limiting
- **📊 Interactive Results**: View SQL code, data previews, and natural language explanations
- **🗂️ Database Explorer**: Browse tables and preview data in real-time
- **💬 Chat Interface**: Conversational interaction with query history
- **⚡ Performance Optimized**: Cached connections and efficient query processing

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Google Gemini API key

### Installation

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd langchain-sql-agent
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
cp .env.example .env
```
Edit `.env` file:
```env
GOOGLE_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-1.5-flash
TEMPERATURE=0
TOP_K=5
DATABASE_URL=sqlite:///chinook.db
```

5. **Get Google Gemini API Key**
   - Visit [Google AI Studio](https://aistudio.google.com/)
   - Create an API key
   - Add it to your `.env` file

### Usage

1. **Run the application**
```bash
streamlit run app.py
```

2. **Access the web interface**
   - Open http://localhost:8501 in your browser
   - Use the sidebar to download the Chinook database (one-time setup)

3. **Start querying**
   - Type questions in the chat interface like:
     - "Show me the top 5 customers by total spending"
     - "Which genres have the most tracks?"
     - "What's the revenue by country?"

## 🗃️ Database Schema

The Chinook database represents a digital media store with:

- **Artists** → **Albums** → **Tracks**
- **Genres**, **MediaTypes**, **Playlists**
- **Customers** → **Invoices** → **InvoiceLines**
- **Employees**

## 💡 Example Queries

Try these sample questions:

- "Top 5 customers by total spend"
- "Revenue by country" 
- "Tracks per genre (top 10)"
- "Albums per artist (top 10)"
- "Which city has the most invoices?"
- "Sales by employee"
- "Longest tracks in the database"

## 🛠️ Technical Architecture

```
Python App
    │
    ├── LangChain SQL Agent
    │   ├── Google Gemini LLM
    │   ├── ReAct Agent Framework
    │   └── SQLDatabase Toolkit
    │
    ├── SQLAlchemy Core
    │   ├── Engine & Connection Pool
    │   └── SQL Expression Language
    │
    └── Streamlit UI
        ├── Chat Interface
        └── Database Browser
```

### Key Components

- **`create_sql_agent()`**: LangChain agent with tool-calling capability
- **`SQLDatabase`**: Database abstraction with schema awareness
- **`@st.cache_resource`**: Performance optimization for expensive resources
- **ReAct Pattern**: Reasoning + Acting for reliable SQL generation

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `GOOGLE_API_KEY` | Google Gemini API key | Required |
| `GEMINI_MODEL` | LLM model to use | `gemini-1.5-flash` |
| `TEMPERATURE` | Model creativity | `0` |
| `TOP_K` | Maximum rows returned | `5` |
| `DATABASE_URL` | Database connection string | `sqlite:///chinook.db` |

### Safety Features

- ✅ **Read-only queries** (SELECT only)
- ✅ **Row limiting** (configurable via TOP_K)
- ✅ **Schema inspection** before query generation
- ✅ **Error handling** with user-friendly messages

## 🚨 Troubleshooting

### Common Issues

1. **"Missing GOOGLE_API_KEY"**
   - Ensure `.env` file exists with your API key
   - Restart the Streamlit app after adding the key

2. **Database connection errors**
   - Use the sidebar button to download Chinook database
   - Check file permissions in the working directory

3. **Query timeout**
   - Reduce TOP_K value in environment variables
   - Simplify complex queries

## 📈 Performance Notes

- **Caching**: LLM, database connections, and agents are cached
- **Connection Pooling**: SQLAlchemy manages database connections efficiently
- **Token Optimization**: Sample rows included in schema context
- **Batch Processing**: Ready for scaling to multiple concurrent users

## 🔮 Future Enhancements

- [ ] Support for other databases (PostgreSQL, MySQL)
- [ ] Query history and favorites
- [ ] Export results to CSV/Excel
- [ ] Custom query templates
- [ ] User authentication and query analytics

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Chinook Database](https://github.com/lerocha/chinook-database) for the sample dataset
- [LangChain](https://langchain.com) for the agent framework
- [Streamlit](https://streamlit.io) for the web interface
- [Google Gemini](https://ai.google.dev) for the LLM capabilities

---

**Note**: This application is designed for demonstration purposes. For production use with sensitive data, implement additional security measures and consider using a more robust database system.

import os
import sqlite3
from dotenv import load_dotenv
import pandas as pd
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain_community.agent_toolkits.sql.base import create_sql_agent
from langchain.agents.agent_types import AgentType
import streamlit as st
import random

# Load environment variables
load_dotenv()

class SQLAgent:
    def __init__(self):
        self.db_path = f"database/sample_{random.randint(1000,9999)}.db"
        self.setup_database()
        self.setup_agent()
    
    def setup_database(self):
        """Initialize and setup the SQLite database with sample data"""
        # Create database directory if it doesn't exist
        os.makedirs("database", exist_ok=True)
        
        # Remove existing corrupted database
        if os.path.exists(self.db_path):
            print("Removing corrupted database...")
            os.remove(self.db_path)
        
        print("Creating new database...")
        self.create_database_from_scratch()
        
        self.db_url = f"sqlite:///{self.db_path}"
        print(f"Database created at: {self.db_path}")
    
    def create_database_from_scratch(self):
        """Create database and tables from scratch"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Create tables
        cursor.execute('''
            CREATE TABLE employees (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                department TEXT NOT NULL,
                salary REAL,
                hire_date DATE
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE products (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                price REAL,
                stock_quantity INTEGER
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE sales (
                id INTEGER PRIMARY KEY,
                product_id INTEGER,
                employee_id INTEGER,
                sale_date DATE,
                quantity INTEGER,
                total_amount REAL,
                FOREIGN KEY (product_id) REFERENCES products (id),
                FOREIGN KEY (employee_id) REFERENCES employees (id)
            )
        ''')
        
        # Insert sample data
        employees_data = [
            (1, 'John Smith', 'Sales', 50000, '2022-01-15'),
            (2, 'Jane Doe', 'Marketing', 60000, '2021-03-20'),
            (3, 'Mike Johnson', 'Sales', 55000, '2022-06-10'),
            (4, 'Sarah Wilson', 'HR', 45000, '2020-11-05'),
            (5, 'David Brown', 'IT', 70000, '2019-08-12')
        ]
        
        products_data = [
            (1, 'Laptop', 'Electronics', 999.99, 50),
            (2, 'Mouse', 'Electronics', 25.50, 100),
            (3, 'Notebook', 'Stationery', 5.99, 200),
            (4, 'Pen', 'Stationery', 1.99, 500),
            (5, 'Monitor', 'Electronics', 299.99, 30)
        ]
        
        sales_data = [
            (1, 1, 1, '2024-01-15', 2, 1999.98),
            (2, 2, 1, '2024-01-16', 5, 127.50),
            (3, 3, 2, '2024-01-17', 10, 59.90),
            (4, 1, 3, '2024-01-18', 1, 999.99),
            (5, 4, 2, '2024-01-19', 20, 39.80),
            (6, 5, 1, '2024-01-20', 3, 899.97)
        ]
        
        cursor.executemany('INSERT INTO employees VALUES (?, ?, ?, ?, ?)', employees_data)
        cursor.executemany('INSERT INTO products VALUES (?, ?, ?, ?, ?)', products_data)
        cursor.executemany('INSERT INTO sales VALUES (?, ?, ?, ?, ?, ?)', sales_data)
        
        conn.commit()
        conn.close()
        print("Database created successfully with sample data!")
    
    def view_database_contents(self):
        """View all data in the database"""
        conn = sqlite3.connect(self.db_path)
        
        print("\n" + "="*50)
        print("DATABASE CONTENTS")
        print("="*50)
        
        # Get all tables
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        
        for table in tables:
            table_name = table[0]
            print(f"\n📊 Table: {table_name}")
            print("-" * 30)
            
            # Get all data from table
            df = pd.read_sql(f"SELECT * FROM {table_name}", conn)
            print(df)
            print(f"Total rows: {len(df)}")
        
        conn.close()
        return "Check console for database contents!"
    
    def setup_agent(self):
        """Initialize the SQL Agent with Gemini"""
        try:
            # Initialize Gemini LLM
            self.llm = ChatGoogleGenerativeAI(
                model="gemini-2.5-flash",
                google_api_key=os.getenv("GOOGLE_API_KEY"),
                temperature=0
            )
            
            # Connect to database
            self.db = SQLDatabase.from_uri(self.db_url)
            
            # Create SQL agent directly
            self.agent = create_sql_agent(
                llm=self.llm,
                db=self.db,
                agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
                verbose=True
            )
            
            print("SQL Agent initialized successfully!")
            
        except Exception as e:
            print(f"Error initializing agent: {e}")
            raise
    
    def query_database(self, natural_language_query):
        """Execute natural language query and return results"""
        try:
            response = self.agent.invoke({"input": natural_language_query})
            return response["output"]
        except Exception as e:
            return f"Error processing query: {str(e)}"

def main():
    """Main function with Streamlit UI"""
    st.set_page_config(
        page_title="SQL Agent - Natural Language to SQL",
        page_icon="🤖",
        layout="wide"
    )
    
    st.title("🤖 SQL Agent - Natural Language Query Interface")
    st.markdown("Ask questions in natural language and get insights from the database!")
    
    # Initialize agent
    if 'agent' not in st.session_state:
        with st.spinner("Initializing SQL Agent and creating database..."):
            try:
                st.session_state.agent = SQLAgent()
                st.success("✅ Agent initialized successfully!")
                st.info("📁 Database created at: database/sample.db")
                
            except Exception as e:
                st.error(f"❌ Failed to initialize agent: {e}")
                return
    
    # Sidebar with database info
    with st.sidebar:
        st.header("Database Information")
        
        if st.button("🔄 View Database Contents"):
            result = st.session_state.agent.view_database_contents()
            st.success(result)
        
        if st.button("🗑️ Recreate Database"):
            if os.path.exists("database/sample.db"):
                os.remove("database/sample.db")
            st.session_state.agent = SQLAgent()
            st.success("Database recreated successfully!")
            st.rerun()
        
        st.header("📋 Example Queries")
        example_queries = [
            "How many employees are there?",
            "Show me all products in the Electronics category",
            "What is the total sales amount?",
            "Which employee made the most sales?",
            "What products are low in stock (less than 50)?",
            "Show sales by department",
            "What is the average salary by department?",
            "List all sales from January 2024"
        ]
        
        for query in example_queries:
            if st.button(f"'{query}'", key=query):
                st.session_state.query = query
    
    # Main query interface
    col1, col2 = st.columns([3, 1])
    
    with col1:
        query = st.text_area(
            "Enter your question:",
            value=st.session_state.get('query', ''),
            placeholder="e.g., How many employees are in the Sales department?",
            height=100
        )
    
    with col2:
        st.write("")
        st.write("")
        execute_btn = st.button("🚀 Execute Query", type="primary", use_container_width=True)
    
    # Execute query
    if execute_btn and query:
        with st.spinner("Processing your query..."):
            try:
                response = st.session_state.agent.query_database(query)
                st.success("✅ Query executed successfully!")
                st.subheader("📊 Result:")
                st.write(response)
                
            except Exception as e:
                st.error(f"❌ Error executing query: {str(e)}")
    
    # Sample data preview
    with st.expander("📁 Sample Data Preview", expanded=True):
        try:
            conn = sqlite3.connect(st.session_state.agent.db_path)
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.subheader("👥 Employees")
                df_employees = pd.read_sql("SELECT * FROM employees", conn)
                st.dataframe(df_employees, use_container_width=True)
            
            with col2:
                st.subheader("📦 Products")
                df_products = pd.read_sql("SELECT * FROM products", conn)
                st.dataframe(df_products, use_container_width=True)
            
            with col3:
                st.subheader("💰 Sales")
                df_sales = pd.read_sql("SELECT * FROM sales", conn)
                st.dataframe(df_sales, use_container_width=True)
            
            conn.close()
        except Exception as e:
            st.error(f"Error loading sample data: {e}")

if __name__ == "__main__":
    main()
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()   # <-- IMPORTANT (loads .env file)

def get_llm():
    api_key = os.getenv("GOOGLE_API_KEY")

    return ChatGoogleGenerativeAI(
        model="gemini-flash-lite-latest",
        temperature=0,
        google_api_key=api_key   # <-- explicitly pass key
    )
def generate_sql(question, columns):
    llm = get_llm()

    prompt = f"""
You are an expert SQL assistant.

Database: SQLite
Table name: sales

Columns: {columns}

Convert the user question into a valid SQLite SQL query.

Rules:
- Use only the given columns.
- Return ONLY SQL query (no explanation).
- Use table name as sales.
- Do not return JSON.
- Do not return markdown.
- Return plain SQL only.

User Question: {question}
"""

    response = llm.invoke(prompt)

    # Convert response to string properly
    sql = response.content

    # Sometimes Gemini returns list of dicts
    if isinstance(sql, list):
        sql = sql[0]

    # If it is dict format
    if isinstance(sql, dict) and "text" in sql:
        sql = sql["text"]

    # Convert final to string
    sql = str(sql)

    # Remove markdown formatting if present
    sql = sql.replace("```sql", "").replace("```", "").strip()

    return sql
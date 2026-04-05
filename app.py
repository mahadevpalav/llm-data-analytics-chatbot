# """
# import streamlit as st
# import pandas as pd
# import matplotlib.pyplot as plt

# from db_helper import load_csv_to_db, run_query
# from llm_helper import generate_sql

# st.set_page_config(page_title="DataSense AI", layout="wide")
# st.title("📊 DataSense AI - Chat with Dataset (Gemini + SQL)")

# uploaded_file = st.file_uploader("Upload CSV Dataset", type=["csv"])

# if uploaded_file:
#     file_path = "uploaded_data.csv"
#     with open(file_path, "wb") as f:
#         f.write(uploaded_file.getbuffer())

#     df = load_csv_to_db(file_path)
#     columns = df.columns.tolist()

#     st.success("Dataset stored in SQLite successfully!")

#     st.subheader("Dataset Preview")
#     st.dataframe(df.head())

#     question = st.text_input("Ask a question (Example: What is total sales?)")

#     if st.button("Ask AI") and question:
#         with st.spinner("Generating SQL using Gemini..."):
#             sql_query = generate_sql(question, columns)

#         st.subheader("Generated SQL Query")
#         st.code(sql_query, language="sql")

#         try:
#             result = run_query(sql_query)

#             st.subheader("Result")
#             st.dataframe(result)

#             # Simple chart if possible
#             if result.shape[1] >= 2:
#                 st.subheader("Chart")
#                 fig, ax = plt.subplots()
#                 ax.plot(result.iloc[:, 0], result.iloc[:, 1])
#                 plt.xticks(rotation=45)
#                 st.pyplot(fig)

#         except Exception as e:
#             st.error(f"Error executing SQL: {e}")

# else:
#     st.info("Upload a CSV file to start.")

#     """
# """
# import streamlit as st
# import pandas as pd
# import matplotlib.pyplot as plt

# from db_helper import load_csv_to_db, run_query
# from llm_helper import generate_sql

# st.set_page_config(page_title="DataSense AI", layout="wide")
# st.title("📊 DataSense AI - AI Data Analyst Chatbot (Gemini + SQL)")

# # Session state for chat
# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []

# uploaded_file = st.file_uploader("Upload CSV Dataset", type=["csv"])

# if uploaded_file:
#     file_path = "uploaded_data.csv"
#     with open(file_path, "wb") as f:
#         f.write(uploaded_file.getbuffer())

#     df = load_csv_to_db(file_path)
#     columns = df.columns.tolist()

#     st.success("Dataset stored in SQLite successfully!")

#     # Dashboard KPIs
#     st.subheader("📌 Quick Dashboard")

#     col1, col2, col3, col4 = st.columns(4)

#     with col1:
#         st.metric("Total Rows", len(df))

#     with col2:
#         if "Sales" in df.columns:
#             st.metric("Total Sales", round(df["Sales"].sum(), 2))
#         else:
#             st.metric("Total Sales", "N/A")

#     with col3:
#         if "Profit" in df.columns:
#             st.metric("Total Profit", round(df["Profit"].sum(), 2))
#         else:
#             st.metric("Total Profit", "N/A")

#     with col4:
#         if "Sales" in df.columns:
#             st.metric("Max Sales", round(df["Sales"].max(), 2))
#         else:
#             st.metric("Max Sales", "N/A")

#     st.subheader("Dataset Preview")
#     st.dataframe(df.head())

#     # Chat section
#     st.subheader("💬 Ask Questions About Your Data")

#     question = st.text_input("Ask a question (Example: Show region wise total sales)")

#     if st.button("Ask AI") and question:
#         with st.spinner("Generating SQL using Gemini..."):
#             sql_query = generate_sql(question, columns)

#         # SQL Safety Check
#         if "drop" in sql_query.lower() or "delete" in sql_query.lower() or "update" in sql_query.lower():
#             st.error("Unsafe SQL query detected. Only SELECT queries are allowed.")
#         else:
#             try:
#                 result = run_query(sql_query)

#                 # Store chat
#                 st.session_state.chat_history.append({
#                     "question": question,
#                     "sql": sql_query,
#                     "result": result
#                 })

#             except Exception as e:
#                 st.error(f"Error executing SQL: {e}")

#     # Show Chat History
#     st.subheader("🗂 Chat History")
#     for chat in st.session_state.chat_history[::-1]:
#         st.markdown(f"### 🧑 Question: {chat['question']}")
#         st.code(chat["sql"], language="sql")
#         st.dataframe(chat["result"])

#         # Chart Logic
#         if chat["result"].shape[1] == 2:
#             st.write("📈 Chart")
#             fig, ax = plt.subplots()
#             ax.bar(chat["result"].iloc[:, 0].astype(str), chat["result"].iloc[:, 1])
#             plt.xticks(rotation=45)
#             st.pyplot(fig)

# else:
#     st.info("Upload a CSV file to start.")
    
#     """

# '''

# import streamlit as st
# import pandas as pd
# import matplotlib.pyplot as plt

# from db_helper import load_csv_to_db, run_query
# from llm_helper import generate_sql

# st.set_page_config(page_title="DataSense AI", layout="wide")
# st.title("📊 DataSense AI - AI Data Analyst Chatbot (Gemini + SQL)")

# # ------------------ Session State ------------------
# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []

# if "df" not in st.session_state:
#     st.session_state.df = None

# if "columns" not in st.session_state:
#     st.session_state.columns = None

# # ------------------ Upload Dataset ------------------
# st.subheader("📁 Upload Dataset")
# uploaded_file = st.file_uploader("Upload CSV Dataset", type=["csv"])

# if uploaded_file:
#     file_path = "uploaded_data.csv"
#     with open(file_path, "wb") as f:
#         f.write(uploaded_file.getbuffer())

#     df = load_csv_to_db(file_path)
#     columns = df.columns.tolist()

#     st.session_state.df = df
#     st.session_state.columns = columns

#     st.success("Dataset uploaded and stored in SQLite successfully!")

# # ------------------ If dataset uploaded ------------------
# if st.session_state.df is not None:
#     df = st.session_state.df
#     columns = st.session_state.columns

#     tab1, tab2, tab3 = st.tabs(["💬 AI Chatbot", "📊 Dashboard", "📄 Dataset Preview"])

#     # ------------------ TAB 1: Chatbot ------------------
#     with tab1:
#         st.subheader("💬 Chat with Your Dataset")

#         question = st.text_input(
#             "Ask a question (Example: Show region wise total sales)",
#             key="question_input"
#         )

#         colA, colB = st.columns([1, 1])

#         with colA:
#             ask_btn = st.button("Ask AI")

#         with colB:
#             clear_btn = st.button("Clear Chat History")

#         if clear_btn:
#             st.session_state.chat_history = []
#             st.success("Chat history cleared!")

#         if ask_btn:
#             if question.strip() == "":
#                 st.warning("Please enter a question.")
#             else:
#                 with st.spinner("Generating SQL using Gemini..."):
#                     sql_query = generate_sql(question, columns)

#                 # SQL Safety Check
#                 if any(word in sql_query.lower() for word in ["drop", "delete", "update", "insert"]):
#                     st.error("Unsafe SQL detected. Only SELECT queries are allowed.")
#                 else:
#                     try:
#                         result = run_query(sql_query)

#                         st.session_state.chat_history.append({
#                             "question": question,
#                             "sql": sql_query,
#                             "result": result
#                         })

#                         st.success("Answer generated successfully!")

#                     except Exception as e:
#                         st.error(f"SQL Execution Error: {e}")

#         # Show latest response
#         if st.session_state.chat_history:
#             latest = st.session_state.chat_history[-1]

#             st.markdown("### ✅ Latest Response")
#             st.markdown(f"**🧑 Question:** {latest['question']}")
#             st.code(latest["sql"], language="sql")
#             st.dataframe(latest["result"])

#             # Chart if possible
#             if latest["result"].shape[1] == 2:
#                 st.markdown("### 📈 Chart")
#                 fig, ax = plt.subplots()
#                 ax.bar(latest["result"].iloc[:, 0].astype(str), latest["result"].iloc[:, 1])
#                 plt.xticks(rotation=45)
#                 st.pyplot(fig)

#         # Full chat history
#         with st.expander("📜 Show Full Chat History"):
#             for chat in st.session_state.chat_history[::-1]:
#                 st.markdown(f"**🧑 Question:** {chat['question']}")
#                 st.code(chat["sql"], language="sql")
#                 st.dataframe(chat["result"])
#                 st.markdown("---")

#     # ------------------ TAB 2: Dashboard ------------------
#     with tab2:
#         st.subheader("📊 Dataset Dashboard")

#         sales_col = None
#         profit_col = None

#         for col in df.columns:
#             if "sale" in col.lower():
#                 sales_col = col
#             if "profit" in col.lower():
#                 profit_col = col

#         # Convert numeric columns safely
#         if sales_col:
#             df[sales_col] = df[sales_col].astype(str).str.replace(",", "")
#             df[sales_col] = pd.to_numeric(df[sales_col], errors="coerce")

#         if profit_col:
#             df[profit_col] = df[profit_col].astype(str).str.replace(",", "")
#             df[profit_col] = pd.to_numeric(df[profit_col], errors="coerce")

#         col1, col2, col3, col4 = st.columns(4)

#         with col1:
#             st.metric("Total Rows", len(df))

#         with col2:
#             if sales_col:
#                 st.metric("Total Sales", round(df[sales_col].sum(), 2))
#             else:
#                 st.metric("Total Sales", "N/A")

#         with col3:
#             if profit_col:
#                 st.metric("Total Profit", round(df[profit_col].sum(), 2))
#             else:
#                 st.metric("Total Profit", "N/A")

#         with col4:
#             if sales_col:
#                 st.metric("Max Sales", round(df[sales_col].max(), 2))
#             else:
#                 st.metric("Max Sales", "N/A")

#         st.markdown("### 📌 Column Data Types")
#         st.write(df.dtypes)

#     # ------------------ TAB 3: Dataset Preview ------------------
#     with tab3:
#         st.subheader("📄 Dataset Preview")

#         show_rows = st.slider("How many rows to display?", 5, 100, 10)
#         st.dataframe(df.head(show_rows))

# else:
#     st.info("Please upload a CSV file to start.")
#     '''
# import streamlit as st
# import pandas as pd
# import matplotlib.pyplot as plt

# from db_helper import load_csv_to_db, run_query
# from llm_helper import generate_sql

# st.set_page_config(page_title="DataSense AI", layout="wide")
# st.title("📊 DataSense AI - AI Data Analyst Chatbot (Gemini + SQL)")

# # ------------------ Session State ------------------
# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []

# if "df" not in st.session_state:
#     st.session_state.df = None

# if "columns" not in st.session_state:
#     st.session_state.columns = None

# # ------------------ Upload Dataset ------------------
# st.subheader("📁 Upload Dataset")
# uploaded_file = st.file_uploader("Upload CSV Dataset", type=["csv"])

# if uploaded_file:
#     file_path = "uploaded_data.csv"
#     with open(file_path, "wb") as f:
#         f.write(uploaded_file.getbuffer())

#     df = load_csv_to_db(file_path)
#     columns = df.columns.tolist()

#     st.session_state.df = df
#     st.session_state.columns = columns

#     st.success("Dataset uploaded and stored in SQLite successfully!")

# # ------------------ If dataset uploaded ------------------
# if st.session_state.df is not None:
#     df = st.session_state.df
#     columns = st.session_state.columns

#     tab1, tab2, tab3 = st.tabs(["💬 AI Chatbot", "📊 Dashboard", "📄 Dataset Preview"])

#     # ------------------ TAB 1: Chatbot ------------------
#     with tab1:
#         st.subheader("💬 Chat with Your Dataset")
#         question = st.text_input(
#             "Ask a question (Example: Show region wise total sales)",
#             key="question_input"
#         )
#         colA, colB = st.columns([1, 1])
#         with colA: ask_btn = st.button("Ask AI")
#         with colB: clear_btn = st.button("Clear Chat History")

#         if clear_btn:
#             st.session_state.chat_history = []
#             st.success("Chat history cleared!")

#         if ask_btn:
#             if question.strip() == "":
#                 st.warning("Please enter a question.")
#             else:
#                 with st.spinner("Generating SQL using Gemini..."):
#                     sql_query = generate_sql(question, columns)
#                 if any(word in sql_query.lower() for word in ["drop", "delete", "update", "insert"]):
#                     st.error("Unsafe SQL detected. Only SELECT queries are allowed.")
#                 else:
#                     try:
#                         result = run_query(sql_query)
#                         st.session_state.chat_history.append({
#                             "question": question,
#                             "sql": sql_query,
#                             "result": result
#                         })
#                         st.success("Answer generated successfully!")
#                     except Exception as e:
#                         st.error(f"SQL Execution Error: {e}")

#         if st.session_state.chat_history:
#             latest = st.session_state.chat_history[-1]
#             st.markdown("### ✅ Latest Response")
#             st.markdown(f"**🧑 Question:** {latest['question']}")
#             st.code(latest["sql"], language="sql")
#             st.dataframe(latest["result"])
#             if latest["result"].shape[1] == 2:
#                 fig, ax = plt.subplots()
#                 ax.bar(latest["result"].iloc[:,0].astype(str), latest["result"].iloc[:,1])
#                 plt.xticks(rotation=45)
#                 st.pyplot(fig)

#         with st.expander("📜 Show Full Chat History"):
#             for chat in st.session_state.chat_history[::-1]:
#                 st.markdown(f"**🧑 Question:** {chat['question']}")
#                 st.code(chat["sql"], language="sql")
#                 st.dataframe(chat["result"])
#                 st.markdown("---")

#     # ------------------ TAB 2: Automatic Dashboard ------------------
#     with tab2:
#         st.subheader("📊 Automated Dataset Dashboard")

#         numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns.tolist()
#         categorical_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()

#         sales_col = next((col for col in df.columns if "sale" in col.lower()), None)
#         profit_col = next((col for col in df.columns if "profit" in col.lower()), None)

#         # Convert numeric columns safely
#         for col in [sales_col, profit_col]:
#             if col:
#                 df[col] = pd.to_numeric(df[col].astype(str).str.replace(",", "").str.strip(), errors="coerce")

#         # Metrics
#         col1, col2, col3, col4, col5 = st.columns(5)
#         col1.metric("Total Rows", len(df))
#         col2.metric("Total Sales", round(df[sales_col].sum(skipna=True),2) if sales_col else "N/A")
#         col3.metric("Total Profit", round(df[profit_col].sum(skipna=True),2) if profit_col else "N/A")
#         col4.metric("Max Sales", round(df[sales_col].max(skipna=True),2) if sales_col else "N/A")
#         col5.metric("Avg Profit", round(df[profit_col].mean(skipna=True),2) if profit_col else "N/A")

#         st.markdown("### 📌 Column Data Types")
#         st.write(df.dtypes)

#         st.markdown("### 📈 Automatic Visualizations")

#         # Auto-select top categorical column for bar chart
#         if categorical_cols:
#             cat_col = categorical_cols[0]
#             counts = df[cat_col].value_counts().nlargest(10)
#             fig, ax = plt.subplots()
#             ax.bar(counts.index.astype(str), counts.values, color="skyblue")
#             plt.xticks(rotation=45)
#             ax.set_ylabel("Count")
#             ax.set_title(f"Top 10 Categories in {cat_col}")
#             st.pyplot(fig)

#         # Pie chart of second categorical column if exists
#         if len(categorical_cols) > 1:
#             pie_col = categorical_cols[1]
#             pie_data = df[pie_col].value_counts().nlargest(5)
#             fig2, ax2 = plt.subplots()
#             ax2.pie(pie_data.values, labels=pie_data.index, autopct="%1.1f%%", startangle=90)
#             ax2.set_title(f"Top 5 {pie_col} Distribution")
#             st.pyplot(fig2)

#         # Histogram of first numeric column
#         if numeric_cols:
#             num_col = numeric_cols[0]
#             fig3, ax3 = plt.subplots()
#             ax3.hist(df[num_col].dropna(), bins=20, color="orange", edgecolor="black")
#             ax3.set_title(f"Histogram of {num_col}")
#             ax3.set_xlabel(num_col)
#             ax3.set_ylabel("Frequency")
#             st.pyplot(fig3)

#         # Correlation heatmap if multiple numeric columns
#         if len(numeric_cols) > 1:
#             corr = df[numeric_cols].corr()
#             fig4, ax4 = plt.subplots(figsize=(8,6))
#             cax = ax4.matshow(corr, cmap="coolwarm")
#             fig4.colorbar(cax)
#             ax4.set_xticks(range(len(numeric_cols)))
#             ax4.set_yticks(range(len(numeric_cols)))
#             ax4.set_xticklabels(numeric_cols, rotation=45, ha="left")
#             ax4.set_yticklabels(numeric_cols)
#             st.pyplot(fig4)

#     # ------------------ TAB 3: Dataset Preview ------------------
#     with tab3:
#         st.subheader("📄 Dataset Preview")
#         show_rows = st.slider("How many rows to display?", 5, 100, 10)
#         st.dataframe(df.head(show_rows))

# else:
#     st.info("Please upload a CSV file to start.")

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from db_helper import load_csv_to_db, run_query
from llm_helper import generate_sql

st.set_page_config(page_title="DataSense AI", layout="wide")
st.title("📊 DataSense AI - AI Data Analyst Chatbot (Gemini + SQL)")

# Session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "df" not in st.session_state:
    st.session_state.df = None

if "columns" not in st.session_state:
    st.session_state.columns = None

# Upload dataset
st.subheader("📁 Upload Dataset")
uploaded_file = st.file_uploader("Upload CSV Dataset", type=["csv"])

if uploaded_file:
    file_path = "uploaded_data.csv"
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    df = load_csv_to_db(file_path)
    columns = df.columns.tolist()

    st.session_state.df = df
    st.session_state.columns = columns

    st.success("Dataset uploaded successfully!")

# If dataset exists
if st.session_state.df is not None:
    df = st.session_state.df
    columns = st.session_state.columns

    st.subheader("💬 Ask Questions")

    question = st.text_input("Ask your question")

    if st.button("Ask AI"):
        if question.strip() == "":
            st.warning("Enter a question")
        else:
            sql_query = generate_sql(question, columns)
            st.code(sql_query)

            try:
                result = run_query(sql_query)
                st.dataframe(result)

                if result.shape[1] == 2:
                    fig, ax = plt.subplots()
                    ax.bar(result.iloc[:, 0].astype(str), result.iloc[:, 1])
                    plt.xticks(rotation=45)
                    st.pyplot(fig)

            except Exception as e:
                st.error(e)

else:
    st.info("Upload a CSV file to start")
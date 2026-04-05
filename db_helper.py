import pandas as pd
from sqlalchemy import create_engine

DB_PATH = "sqlite:///datasense.db"

def load_csv_to_db(csv_path, table_name="sales"):
    df = pd.read_csv(csv_path)
    engine = create_engine(DB_PATH)
    df.to_sql(table_name, engine, if_exists="replace", index=False)
    return df

def run_query(sql_query):
    engine = create_engine(DB_PATH)
    return pd.read_sql(sql_query, engine)
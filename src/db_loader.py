import pandas as pd
from db_connector import engine, wrapper

pd.set_option('display.max_columns', None)

def load_csv_to_sql(filepath, name):
    df = pd.read_csv(filepath, encoding='latin-1', delimiter=';')
    df.to_sql(
        name=name,
        con=engine,
        if_exists='replace',
        index=False
    )

def load_xlsx_to_sql(filepath, name):
    df = pd.read_excel(filepath)
    df.to_sql(
        name=name,
        con=engine,
        if_exists='replace',
        index=False
    )

def execute_query(query):
    with engine.connect() as conn:
        conn.execute(wrapper(query))
        conn.commit()

def execute_query_to_dataframe(query):
    return pd.read_sql(query, con=engine)

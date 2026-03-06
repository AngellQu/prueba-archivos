import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

user = os.getenv("DB_USER")
password = os.getenv("USER_PASSWORD")
host = os.getenv("DB_HOST")
database = os.getenv("DATABASE")
database_url =  f"mysql+pymysql://{user}:{password}@{host}:3306/{database}"

engine = create_engine(database_url)
wrapper = text
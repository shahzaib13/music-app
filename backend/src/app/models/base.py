from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import create_engine
from sqlalchemy import text
from dotenv import load_dotenv
import os

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL, echo=True)



class Base(DeclarativeBase):
    pass

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        print("Database connection successful.")
        print(result.scalar())

except Exception as e:
    print("Database connection failed.")
    print(e)

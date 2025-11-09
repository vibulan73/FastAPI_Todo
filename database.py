from sqlalchemy import create_engine; #enabling interaction with various database systems 
from sqlalchemy.orm import sessionmaker, declarative_base; #tools for managing database sessions and defining models
from dotenv import load_dotenv; #loading environment variables from a .env file
import os; #interacting with the operating system

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL") #get the database URL from environment variables
engine = create_engine(DATABASE_URL) #create a database engine using the URL
SessionLocal = sessionmaker(bind=engine, autoflush=False) #configure a session factory for database interactions
Base = declarative_base() #base class for defining database models
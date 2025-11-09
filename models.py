from sqlalchemy import Column, Integer, String, Boolean; #importing necessary SQLAlchemy components for defining models
from database import Base; #importing the Base class from the database module

class Todo(Base):
    __tablename__ = "todos"  # Defining the table name in the database

    id = Column(Integer, primary_key=True, index=True)  # Unique identifier for each todo item
    title = Column(String, index=True)  # Title of the todo item
    description = Column(String, index=True)  # Description of the todo item
    completed = Column(Boolean, default=False)  # Status of the todo item (completed or not)


from pydantic import BaseModel; #importing BaseModel from pydantic for data validation and settings management

class TodoBase(BaseModel):
    title: str  # Title of the todo item
    description: str | None = None  # Description of the todo item
    completed: bool = False  # Status of the todo item (completed or not), default is False

class TodoCreate(TodoBase):
    pass  # Inherits all fields from TodoBase for creating a new todo item

class Todo(TodoBase):
    id: int  # Unique identifier for each todo item

    class Config:
        orm_mode = True  # Enable compatibility with ORM objects
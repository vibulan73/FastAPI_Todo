from fastapi import FastAPI, Depends, HTTPException
from schemas import Todo as TodoSchema, TodoCreate
from sqlalchemy.orm import Session
from database import SessionLocal, Base, engine
from models import Todo
Base.metadata.create_all(bind = engine)

app = FastAPI()

#Dependency for DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

#POST - Create a new todo item
@app.post("/todos", response_model=TodoSchema) #Endpoint to create a new todo item
def create(todo: TodoCreate, db: Session = Depends(get_db)):  #Dependency injection for database session
    db_todo = Todo(**todo.dict())   #Create a new Todo instance from the request data
    db.add(db_todo) #Add the new todo item to the database session
    db.commit() #Commit the transaction to save the new todo item in the database
    db.refresh(db_todo) #Refresh the instance to get the updated data from the database
    return db_todo  #Return the created todo item


#GET - All Todos
@app.get("/todos", response_model=list[TodoSchema]) #Endpoint to retrieve all todo items
def read_todos(db: Session = Depends(get_db)):  #Dependency injection for database session
    return db.query(Todo).all()  #Query the database for all todo items and return them

#GET - Get single todo
@app.get("/todos/{todo_id}", response_model=TodoSchema) #Endpoint to retrieve a single todo item by its ID
def read_todo(todo_id: int, db: Session = Depends(get_db)):  #Dependency injection for database session
    todo = db.query(Todo).filter(Todo.id == todo_id).first()  #Query the database for the todo item with the specified ID
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")  #Raise a 404 error if the todo item is not found
    return todo  #Return the retrieved todo item

#PUT - Update Todo
@app.put("/todos/{todo_id}", response_model=TodoSchema) #Endpoint to update an existing todo item by its ID
def update_todo(todo_id:int,  updated: TodoCreate, db: Session = Depends(get_db)):  #Dependency injection for database session
    todo = db.query(Todo).filter(Todo.id == todo_id).first()  #Query the database for the todo item with the specified ID
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")  #Raise a 404 error if the todo item is not found
    for key, value in updated.dict().items():
        setattr(todo, key, value)  #Update the todo item with the new data
    db.commit()  #Commit the transaction to save the changes in the database
    db.refresh(todo)  #Refresh the instance to get the updated data from the database
    return todo  #Return the updated todo item

#DELETE - Delete Todo
@app.delete("/todos/{todo_id}") #Endpoint to delete a todo item by its ID
def delete_todo(todo_id:int, db: Session = Depends(get_db)):  #Dependency
    todo = db.query(Todo).filter(Todo.id == todo_id).first()  #Query the database for the todo item with the specified ID
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")  #Raise a 404 error if the todo item is not found
    db.delete(todo)  #Delete the todo item from the database session
    db.commit()  #Commit the transaction to save the changes in the database
    return {"message": "Todo deleted successfully"}  #Return a success message 
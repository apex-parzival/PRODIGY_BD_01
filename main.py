from fastapi import FastAPI, HTTPException, status
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from typing import Dict, List, Optional
from uuid import UUID, uuid4
from models import User, UserCreate
import uvicorn

app = FastAPI()

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# In-memory storage
users_db: Dict[UUID, User] = {}

@app.get("/")
def read_root():
    return FileResponse('static/index.html')

@app.post("/users", response_model=User, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate):
    # Check if email already exists
    for existing_user in users_db.values():
        if existing_user.email == user.email:
            raise HTTPException(status_code=400, detail="Email already registered")
    
    new_user = User(id=uuid4(), **user.model_dump())
    users_db[new_user.id] = new_user
    return new_user

@app.get("/users/{user_id}", response_model=User)
def read_user(user_id: UUID):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    return users_db[user_id]

@app.get("/users", response_model=List[User])
def read_users(search: Optional[str] = None):
    if search:
        search_lower = search.lower()
        return [
            user for user in users_db.values()
            if search_lower in user.name.lower() or
               search_lower in user.email.lower() or
               search_lower in str(user.age)
        ]
    return list(users_db.values())

@app.put("/users/{user_id}", response_model=User)
def update_user(user_id: UUID, user_update: UserCreate):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Check email uniqueness if email is being updated
    for existing_user_id, existing_user in users_db.items():
        if existing_user.email == user_update.email and existing_user_id != user_id:
             raise HTTPException(status_code=400, detail="Email already registered")

    updated_user = User(id=user_id, **user_update.model_dump())
    users_db[user_id] = updated_user
    return updated_user

@app.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: UUID):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    del users_db[user_id]

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)

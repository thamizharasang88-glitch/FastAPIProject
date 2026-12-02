from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title = "Welcome to FastAPI")

@app.get("/")

def root():
    return {"message":"Hello FastAPI"}

@app.get("/users/{userid}")
def get_user_id(userid:int):
    return {"userid" :  userid, "type":type(userid)}

@app.get("/search")
def search(q: str, page: int = 1 , limit: int = 10):
    return { "q" : q, "page" : page, "limit" : limit}

class UserCreate(BaseModel):
    name : str
    age : int 
    email : str

@app.post("/adduser")
def create_user(payload: UserCreate):
    return {"created" : True, "user" : payload.model_dump()}
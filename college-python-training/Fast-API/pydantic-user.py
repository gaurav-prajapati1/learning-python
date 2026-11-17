from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
class User(BaseModel):
    name:str
    age:int
@app.post("/user")
def user(user:User):
    return {
        "message":"User Created","data":user
    }
 #going to act as a web server to run our fastapi
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List


class Fruit(BaseModel):
    name: str
    
class Fruits(BaseModel):
    fruits: List[Fruit]
    
app = FastAPI()

# and we are going to create a lists of origins that are allowed, and a inside a list here we are going to define the endpoint of the url of our frontend server 

origins = [
    # which is where we are going to run our react server at devlopment
    "http://localhost:5173"
]

#fastapi cors(cross origin resource sharing)
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

memory_db = {"fruits": []}

@app.get("/fruits", response_model=Fruits)
 # simply return all the fruits
def get_fruits():
    return Fruits(fruits=memory_db["fruits"])
 
@app.post("/fruits")
def add_fruits(fruit: Fruit):
    memory_db["fruits"].append(fruit)
    return fruit

if __name__=="__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
    
    
       
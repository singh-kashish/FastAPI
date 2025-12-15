from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
app = FastAPI()
class Item(BaseModel) :
     text : Optional[str] = None #To make text required, remove = None
     is_done : bool = False
items : List[Item]= []
@app.get("/")
def root():
    return {"Hello":"World"}
@app.post("/items")
def create_item(item:Item):
    items.append(item)
    return item
# Test using raw and json for create_item using POST method
# {
#   "text": "b",
#   "is_done": false
# }
@app.get("/items/")
def getItems()-> List[Item]:
        return items
# Test using Get, to baseUrl/items/ for getItems
@app.get("/items/{item_id}")
def get_item(item_id: int) -> Item:
    if item_id < len(items):
         return items[item_id]
    else:
         raise HTTPException(status_code=404,detail="Item not Found")
# Test using http://127.0.0.1:8000/items/1, with query param or directly change number after items/x
@app.get("/listItems")
def getList(limit : int = 10) -> List[Item]:
     return items[0:limit]
# Test using Get request with query param limit and value, http://127.0.0.1:8000/listItems/?limit=1

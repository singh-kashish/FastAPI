from fastapi import FastAPI, HTTPException
app = FastAPI()
items = []
@app.get("/")
def root():
    return {"Hello":"World"}
@app.post("/items")
def create_item(item:str):
    items.append(item)
    return item
@app.get("/items/{item_id}")
def get_item(item_id: int) -> str:
    if item_id < len(items):
         return items[item_id]
    else:
         raise HTTPException(status_code=404,detail="Item not Found")
@app.get("/items/")
def getItems()-> list[str]:
        return items
@app.get("/listItems")
def getList(limit : int = 10):
     return items[0:limit]

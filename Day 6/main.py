from fastapi import FastAPI
from typing import Optional
app = FastAPI()

@app.get("/")
async def read_root():
    return {"Message": "FastAPI is running"}
# Execute with: uvicorn fastapi:app --reload

@app.get("/items")
async def read_items():
    return {"Items": ["item1","item2","item3"]}

@app.get("/items/{limit}")
async def read_item(limit):
    return {"Data:" f'{limit} showed correctly'}

@app.get("/itemslist/")
async def read_items_pub(limit: int, published: bool, sort: Optional[str] = None):
    if(published):
        return {"Data": f'{limit} published testing {sort}'}
    else:
        return {"Data": f'{limit} is not published testing {sort}'}
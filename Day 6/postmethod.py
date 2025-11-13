from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel

app = FastAPI()

item_dict = {}  # Changed from () to {}

class Item(BaseModel):
    name: str
    description: str
    price: int
    tax: Optional[int] = None  # Made tax optional with a default of None

@app.post("/items/")
async def create_item(item: Item):
    item_dict = item.model_dump()  # convert data into dict format
    print(item_dict)
    if item.tax:
        total = item.price + item.tax
        item_dict.update({"total_price": total})
    return item_dict

# Add a simple GET endpoint to test
@app.get("/")
async def root():
    return {"message": "Hello World"}
from typing import Union
from fastapi import FastAPI
from redis_om import get_redis_connection, HashModel
from config import (
    REDIS_HOST,
    REDIS_PASSWORD,
    REDIS_PORT
)

app = FastAPI()

redis = get_redis_connection(
    host=REDIS_HOST,
    port=REDIS_PASSWORD,
    password=REDIS_PORT,
    decode_responses=True
)



@app.get("/")
async def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
async def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}
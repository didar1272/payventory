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
    password=REDIS_PASSWORD,
    port=REDIS_PORT,
    decode_responses=True,
    username="default",
)

class Product(HashModel):
    name: str
    price: float
    quantity: int
    class Meta:
        database = redis

@app.get('/products')
def all():
    return Product.all_pks()


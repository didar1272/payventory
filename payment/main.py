from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.background import BackgroundTasks
from redis_om import get_redis_connection, HashModel
from starlette.requests import Request
import requests, time, json
from config import (
    REDIS_HOST,
    REDIS_PASSWORD,
    REDIS_PORT
)


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=['http://localhost:3000'],
    allow_methods=['*'],
    allow_headers=['*']
)

redis = get_redis_connection(
    host=REDIS_HOST,
    password=REDIS_PASSWORD,
    port=REDIS_PORT,
    decode_responses=True,
    username="default",
)

class Order(HashModel):
    product_id: str
    price: float
    fee: float
    total: float
    quantity: int
    status: str

    class Meta:
        database = redis


@app.get('/order/{pk}')
def get_order(pk: str):
    return Order.get(pk)

@app.post('/order')
async def create_order(request: Request, 
            background_tasks: BackgroundTasks):
    body = await request.json()

    req = requests.get('http://localhost:8000/product/%s' % body.get('id'))

    product = req.json()

    order = Order(
        product_id=body.get('id'),
        price=product.get('price'),
        fee=0.2 * product.get('price'),
        total=1.2 * product.get('price'),
        quantity=body.get('quantity'),
        status='Pending'
    )
    order.save()

    background_tasks.add_task(order_completed, order)

    return order


def order_completed(order: Order):
    time.sleep(5.0)
    order.status = 'Completed'
    order.save()
    redis.xadd('order_completed', order.model_dump(), '*') #redis streams
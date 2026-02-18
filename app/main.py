# from fastapi import FastAPI
# from pydantic import BaseModel
# import redis
# import json

# app = FastAPI()

# r = redis.Redis(host="redis", port=6379, decode_responses=True)

# class Job(BaseModel):
#     task: str

# @app.get("/")
# def home():
#     return {"message": "FastAPI + Redis Queue Running"}

# @app.post("/add-job")
# def add_job(job: Job):
#     r.lpush("queue", json.dumps(job.dict()))
#     return {"status": "Job added to queue"}

from fastapi import FastAPI
from pydantic import BaseModel
import redis
import json

app = FastAPI()
r = redis.Redis(host="redis", port=6379, decode_responses=True)

class Order(BaseModel):
    order_id: int
    email: str
    amount: float

@app.post("/create-order")
def create_order(order: Order):
    r.lpush("queue", json.dumps(order.dict()))
    return {"status": f"Order {order.order_id} added to processing queue"}

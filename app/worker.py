# import redis
# import json
# import time

# # Connect to Redis service
# r = redis.Redis(host="redis", port=6379, decode_responses=True)

# print("Worker started... Waiting for jobs.")

# while True:
#     job = r.brpop("queue")  # Blocking pop (waits until job arrives)
#     if job:
#         _, data = job
#         task = json.loads(data)
#         print("Processing job:", task, flush=True)
#         time.sleep(5)  # simulate processing
#         print("Finished job:", task, flush=True)

import redis
import json
import time
import socket

r = redis.Redis(host="redis", port=6379, decode_responses=True)

worker_name = socket.gethostname()

print(f"Worker {worker_name} started...", flush=True)

while True:
    job = r.brpop("queue")
    if job:
        _, data = job
        order = json.loads(data)

        print(f"[{worker_name}] Processing Order {order['order_id']}", flush=True)

        # Step 1: Save order
        time.sleep(2)
        print(f"[{worker_name}] Order saved", flush=True)

        # Step 2: Send confirmation email
        time.sleep(3)
        print(f"[{worker_name}] Confirmation email sent to {order['email']}", flush=True)

        # Step 3: Generate invoice
        time.sleep(2)
        print(f"[{worker_name}] Invoice generated for ₹{order['amount']}", flush=True)

        print(f"[{worker_name}] Order {order['order_id']} completed\n", flush=True)

import requests
import random
import time

start = time.time()

for i in range(10000):
    random_id = f"random_{random.randint(1, 1000000)}"
    requests.get(f"http://localhost:8000/user/{random_id}")

print("Time:", time.time() - start)
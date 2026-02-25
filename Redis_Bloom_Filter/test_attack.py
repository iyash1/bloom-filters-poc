import requests
import random
import time

start = time.time()

# Simulate 10,000 random user ID lookups to test the Bloom filter's performance and false positive rate
for i in range(10000):
    random_id = f"random_{random.randint(1, 1000000)}"
    requests.get(f"http://localhost:8000/user/{random_id}")

print("Time:", time.time() - start)
import os
import redis
import psycopg2
from dotenv import load_dotenv

# ------------------------------------------------------
# Load environment variables and initialize connections
# ------------------------------------------------------
load_dotenv()

# ------------------------------------------------------
# Redis connection
# ------------------------------------------------------
r = redis.Redis(host=os.getenv("REDIS_HOST"), port=os.getenv("REDIS_PORT"), decode_responses=True)

# ------------------------------------------------------
# PostgreSQL connection
# ------------------------------------------------------
conn = psycopg2.connect(
    dbname=os.getenv("POSTGRES_DB"),
    user=os.getenv("POSTGRES_USER"),
    password=os.getenv("POSTGRES_PASSWORD"),
    host=os.getenv("POSTGRES_HOST"),
    port=os.getenv("POSTGRES_PORT")
)
cur = conn.cursor()

# ------------------------------------------------------
# Load users into Bloom filter from the database
# ------------------------------------------------------
cur.execute("SELECT id FROM users")
users = cur.fetchall()

for user in users:
    r.execute_command("BF.ADD", "users_filter", user[0])

print("Bloom filter loaded.")
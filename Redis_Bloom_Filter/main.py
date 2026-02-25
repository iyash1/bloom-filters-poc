import os, time
import redis
import psycopg2
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException

load_dotenv()
app = FastAPI()

# Redis
r = redis.Redis(host=os.getenv("REDIS_HOST"), port=os.getenv("REDIS_PORT"), decode_responses=True)

# PostgreSQL
conn = psycopg2.connect(
    dbname=os.getenv("POSTGRES_DB"),
    user=os.getenv("POSTGRES_USER"),
    password=os.getenv("POSTGRES_PASSWORD"),
    host=os.getenv("POSTGRES_HOST"),
    port=os.getenv("POSTGRES_PORT")
)
cur = conn.cursor()

@app.get("/user/{user_id}")
def get_user(user_id: str):
    
    # Step 1: Bloom filter check
    if not r.execute_command("BF.EXISTS", "users_filter", user_id):
        return {"status": "not found (bloom filtered)"}
    
    # Step 2: Query DB
    cur.execute("SELECT name FROM users WHERE id = %s", (user_id,))
    result = cur.fetchone()
    
    if not result:
        raise HTTPException(status_code=404, detail="User not found")
    
    return {"id": user_id, "name": result[0]}
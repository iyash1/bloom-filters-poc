import os
import redis
import psycopg2
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException

# ------------------------------------------------------
# Load environment variables and initialize connections
# ------------------------------------------------------
load_dotenv()
app = FastAPI()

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
# API endpoint to get user information
# ------------------------------------------------------
@app.get("/user/{user_id}")
def get_user(user_id: str):
    
    # Step 1: Bloom filter check if the user migh exist or not
    if not r.execute_command("BF.EXISTS", "users_filter", user_id):
        return {"status": "not found (bloom filtered)"}
    
    # Step 2: Query DB if the user might exist
    cur.execute("SELECT name FROM users WHERE id = %s", (user_id,))
    result = cur.fetchone()
    
    # If result is None, it means the user does not exist in the database, which is a false positive from the Bloom filter.
    # In this case, we return a 404 error indicating that the user was not found.
    if not result:
        raise HTTPException(status_code=404, detail="User not found")
    
    # If the user exists, we return the user information. 
    # This is a true positive case where the Bloom filter correctly indicated that the user might exist, and the database query confirmed it.
    return {"id": user_id, "name": result[0]}
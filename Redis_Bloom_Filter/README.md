
# Bloom Filters POC 🚀

A proof-of-concept project demonstrating Redis Bloom Filters for efficient user existence checking before database queries.

## 📋 Project Overview

This project implements a **bloom filter** optimization pattern to reduce unnecessary database queries. When checking if a user exists, a bloom filter provides a fast, memory-efficient probabilistic check before hitting PostgreSQL.

## 📁 Project Structure

```
Redis_Bloom_Filter/
├── load_all.py              # Script to populate bloom filter from DB
├── main.py                  # FastAPI server with bloom filter lookup
├── test_attack.py           # Script to simulate DoS attack on DB
├── .env                     # Environment variables
├── requirements.txt         # Required libraries to run the project
└── README.md               
```

## 🔧 File Purposes

| File | Purpose |
|------|---------|
| **load_all.py** | Loads all user IDs from PostgreSQL into Redis bloom filter |
| **main.py** | FastAPI endpoint that checks bloom filter before querying DB |
| **test_attack.py** | Simulates 10,000 random user requests to test performance |
| **.env** | Stores database and Redis connection credentials |

## 📦 Requirements

- Python 3.12+
- PostgreSQL 15+
- Redis 7.4+ (with RedisBloom module)
- Conda

## ⚙️ Setup Instructions

### 1️⃣ Create Conda Environment

```bash
conda create -n bloom-poc python=3.10
conda activate bloom-poc
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

**(or)**


```bash
pip install fastapi uvicorn redis psycopg2-binary python-dotenv
```

### 3️⃣ Configure Environment

Update `.env` with your PostgreSQL and Redis credentials.

### 4️⃣ Initialize Bloom Filter

```bash
python load_all.py
```

### 5️⃣ Run FastAPI Server

```bash
uvicorn main:app --reload
```

### 6️⃣ Load Test

```bash
python test_attack.py
```

## 🎯 How It Works

1. **Load Phase**: `load_all.py` reads user IDs from PostgreSQL and populates a Redis bloom filter
2. **Query Phase**: `main.py` endpoint checks bloom filter first (O(1) lookup)
3. **Test Phase**: `test_attack.py` simulates attack with random IDs to measure performance

## 🚀 API Endpoint

```
GET /user/{user_id}
```

Returns user details if found, or 404 if not found (or bloom filtered).

## 💡 Benefits

✅ Reduces database load by ~90% for non-existent users  
✅ O(1) memory-efficient space  
✅ Fast probabilistic lookups  

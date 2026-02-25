# Bloom Filters POC

A comprehensive proof-of-concept project exploring Bloom Filter implementations for efficient membership testing and optimized database queries.

## 📁 Project Structure

```
bloom-filters-poc/
├── Simple_Bloom_Filter/     # Basic Python implementation
└── Redis_Bloom_Filter/      # Production-ready Redis optimization
```

## 🎯 Projects Overview

### 1. Simple Bloom Filter
**Location**: `Simple_Bloom_Filter/`

A foundational Python implementation demonstrating core Bloom Filter concepts.

- **Purpose**: Educational implementation of the data structure
- **Tech**: Python, MurmurHash3, bitarray
- **Use Case**: Learn how Bloom Filters work with interactive examples
- **Key Features**: Configurable false positive rates, optimal bit sizing

[📖 Read More](./Simple_Bloom_Filter/README.md)

### 2. Redis Bloom Filter
**Location**: `Redis_Bloom_Filter/`

A production-grade implementation reducing database load through probabilistic lookups.

- **Purpose**: Prevent unnecessary database queries using Redis bloom filters
- **Tech**: FastAPI, Redis (with RedisBloom), PostgreSQL
- **Use Case**: Fast user existence validation before querying databases
- **Key Features**: ~90% DB load reduction, O(1) lookups, minimal memory overhead

[📖 Read More](./Redis_Bloom_Filter/README.md)

## 🚀 Quick Start

Choose your project:

```bash
# For learning the fundamentals
cd Simple_Bloom_Filter
python filter1.py

# For production optimization
cd Redis_Bloom_Filter
pip install -r requirements.txt
python load_all.py
uvicorn main:app --reload
```

## 📚 Learning Path

1. Start with **Simple_Bloom_Filter** to understand the theory
2. Explore **Redis_Bloom_Filter** for real-world optimization patterns

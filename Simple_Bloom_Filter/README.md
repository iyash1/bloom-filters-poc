
# Bloom Filter Implementation

A simple Python implementation of a Bloom Filter data structure for efficient membership testing.

## Overview

A Bloom Filter is a space-efficient probabilistic data structure that tests whether an element is a member of a set. It allows false positives but never false negatives.

## Features

- Optimal bit array size calculation based on expected items and false positive rate
- Configurable hash functions using MurmurHash3
- Add items to the filter
- Check if items might be in the filter

## Requirements

```bash
pip install mmh3 bitarray
```

## Usage

Run the program:

```bash
python filter1.py
```

Follow the interactive prompts:
- Enter strings to add to the Bloom Filter
- Type `exit` to quit

## Example

```
Enter a string to add to the Bloom Filter: hello
The string 'hello' is NOT in the Bloom Filter. Adding it now.

Enter a string to add to the Bloom Filter: hello
The string 'hello' MIGHT already be in the Bloom Filter.
```

## Parameters

- **n_items**: Expected number of items (default: 1000)
- **false_positive_rate**: Desired false positive rate (default: 0.01 or 1%)
- **m**: Optimal bit array size
- **k**: Optimal number of hash functions

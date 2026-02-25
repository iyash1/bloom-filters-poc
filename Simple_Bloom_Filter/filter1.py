# ----------------------------------------------------
# Bloom Filter Implementation in Python
# This code implements a Bloom Filter, which is a 
# space-efficient probabilistic data structure used to 
# test whether an element is a member of a set. 
# It allows for false positives but not false negatives.
# -----------------------------------------------------

# Required libraries:
import mmh3
import math
from bitarray import bitarray

# -----------------------------------------------------
# Bloom Filter class definition
# n_items: expected number of items to be stored in the Bloom Filter
# false_positive_rate: desired false positive rate (e.g., 0.01 for 1%)
# The add method adds an item to the Bloom Filter, while the might_contain method checks if an item might be in the Bloom Filter.
# ------------------------------------------------------
class BloomFilter:
    def __init__(self, n_items, false_positive_rate):
        self.n = n_items
        self.p = false_positive_rate
        
        # Optimal size of the bit array
        # m = -(n * ln(p)) / (ln(2)^2)
        self.m = int(-(n_items * math.log(false_positive_rate)) / (math.log(2) ** 2))
        
        # Optimal number of hash functions
        # k = (m / n) * ln(2)
        self.k = int((self.m / n_items) * math.log(2))
        
        # Initialize the bit array, all bits set to 0
        self.bit_array = bitarray(self.m)
        self.bit_array.setall(0)

    # Add an item to the Bloom Filter by hashing it k times and setting the corresponding bits in the bit array.
    def add(self, item):
        for i in range(self.k):
            digest = mmh3.hash(item, i) % self.m
            self.bit_array[digest] = 1

    # Check if an item might be in the Bloom Filter by hashing it k times and checking the corresponding bits in the bit array. 
    # If any of the bits are 0, the item is definitely not in the Bloom Filter. 
    # If all bits are 1, the item might be in the Bloom Filter (with a possibility of a false positive).
    def might_contain(self, item):
        for i in range(self.k):
            digest = mmh3.hash(item, i) % self.m
            if self.bit_array[digest] == 0:
                return False
        return True

def main(bf, input):
    try:
        is_added = bf.might_contain(input)
        print(is_added)
        print(f"Bloom Filter parameters: n={bf.n}, p={bf.p}, m={bf.m}, k={bf.k}")
        if is_added:
            print(f"The string '{input}' MIGHT already be in the Bloom Filter.\n")
        else:
            print(f"The string '{input}' is NOT in the Bloom Filter. Adding it now.\n")
            bf.add(input)
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    try:
        bf = BloomFilter(1000, 0.01)
        while True:
            user_input = input("Enter a string to add to the Bloom Filter: ")
            if user_input.lower() == 'exit':
                print("Exiting the program.\n")
                break

            if not user_input:
                print("Input cannot be empty. Please try again.\n")
                continue
            
            main(bf, user_input)
    except Exception as e:
        print(f"An error occurred while getting user input: {e}")
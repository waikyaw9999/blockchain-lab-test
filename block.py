import hashlib
import json

class Block:
    def __init__(self, timestamp, data, previous_hash=''):
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        # STUDENT TODO 1: Combine previous_hash, timestamp, and json.dumps(data) into a single string
        # Hint: Make sure to convert timestamp to a string if it isn't already!
        input_string = # FILL IN HERE

        # We generate the SHA256 hash for you
        return hashlib.sha256(input_string.encode('utf-8')).hexdigest()

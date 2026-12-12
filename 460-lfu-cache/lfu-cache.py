
from collections import defaultdict, OrderedDict

class LFUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity

        # Stores key -> value
        self.key_to_val = {}

        # Stores key -> frequency
        self.key_to_freq = {}

        # Stores frequency -> ordered keys
        self.freq_to_keys = defaultdict(OrderedDict)

        # Minimum frequency currently present
        self.min_freq = 0

    def update_freq(self, key):

        # Get current frequency
        freq = self.key_to_freq[key]

        # Remove key from its current frequency group
        del self.freq_to_keys[freq][key]

        # If this group becomes empty
        if not self.freq_to_keys[freq]:

            del self.freq_to_keys[freq]

            # Update minimum frequency
            if self.min_freq == freq:
                self.min_freq += 1

        # Increase frequency
        self.key_to_freq[key] += 1

        # Add key to the new frequency group
        new_freq = self.key_to_freq[key]
        self.freq_to_keys[new_freq][key] = True

    def get(self, key: int) -> int:

        if key not in self.key_to_val:
            return -1

        # Increase frequency because key was accessed
        self.update_freq(key)

        return self.key_to_val[key]

    def put(self, key: int, value: int) -> None:

        if self.capacity == 0:
            return

        # If key already exists
        if key in self.key_to_val:

            self.key_to_val[key] = value
            self.update_freq(key)
            return

        # If cache is full
        if len(self.key_to_val) >= self.capacity:

            # Get least recently used key
            # among the minimum frequency keys
            lfu_key, _ = self.freq_to_keys[self.min_freq].popitem(last=False)

            # Delete it from other dictionaries
            del self.key_to_val[lfu_key]
            del self.key_to_freq[lfu_key]

        # Insert new key
        self.key_to_val[key] = value
        self.key_to_freq[key] = 1

        # New key has frequency 1
        self.freq_to_keys[1][key] = True

        # Reset minimum frequency
        self.min_freq = 1

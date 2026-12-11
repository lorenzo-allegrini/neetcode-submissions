class TimeMap:
    def __init__(self):
        self.dictionary = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.dictionary:
            self.dictionary[key] = []

        self.dictionary[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        history = self.dictionary.get(key, [])
        left, right = 0, len(history) - 1
        result = ""

        while left <= right:
            mid = (left + right) // 2
            stored_time, value = history[mid]

            if stored_time <= timestamp:
                result = value
                left = mid + 1   # Look for a later valid timestamp
            else:
                right = mid - 1  # This timestamp is too late

        return result
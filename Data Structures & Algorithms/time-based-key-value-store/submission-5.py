class TimeMap:

    def __init__(self):
        self.dictionary = {}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.dictionary[(key, timestamp)] = value
        

    def get(self, key: str, timestamp: int) -> str:
        if (key, timestamp) in self.dictionary:
            return self.dictionary[(key, timestamp)]
        else: 
           for i in range(timestamp - 1, -1 , -1):
                if (key, i) in self.dictionary :
                    return self.dictionary[(key, i)]
        return ""
        

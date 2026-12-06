class TimeMap:

    def __init__(self):

        # initalise empty dictionary
        self.store = {}
        


    def set(self, key: str, value: str, timestamp: int) -> None:

        #create empty list if key does not exist
        if key not in self.store:
            self.store[key] = []
        
        # append timestamp + value
        self.store[key].append([timestamp, value])



    def get(self, key: str, timestamp: int) -> str:

        #check if key exists
        if key not in self.store:
            return ""

        #retrieve list associated w key
        values = self.store[key]

        # initalise search boundaries
        left = 0 
        right = len(values) - 1
        result = ""

        while left <= right:
            mid = (left + right)//2

            # valid timestamp - search right side
            if values[mid][0] <= timestamp:
                result = values[mid][1]
                left = mid + 1
            
            # invalid timestamp -- search left side
            else:
                right = mid - 1
            
        return result

        

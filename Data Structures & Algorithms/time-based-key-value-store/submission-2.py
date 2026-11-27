class TimeMap:

    def __init__(self):
        self.time_map = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        
        if key not in self.time_map:
            self.time_map[key] = [[timestamp, value]]
        
        else:
            self.time_map[key].append([timestamp, value])
        

    def get(self, key: str, timestamp: int) -> str:
        
        if key in self.time_map:
            values = self.time_map[key]
        else:
            return ""
        
        l, r = 0, len(values)

        while l < r:
            m = (l + r) // 2

            if timestamp < values[m][0]:
                r = m

            else:
                l = m + 1

        if l == 0:
            return ""
        else:
            return values[l-1][1] 




        

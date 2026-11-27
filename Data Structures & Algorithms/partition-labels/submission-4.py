class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        res = []
        last = {c:i for i,c in enumerate(s)}
        
        length, end = 0,0
        for i, c in enumerate(s):
            length += 1
            end = max(end, last[c])

            if i == end:
                res.append(length)
                length = 0
            
        return res

        





        
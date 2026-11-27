class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        res = []
        count = Counter(s)
        remaining  = set()


        l, r = 0, 0

        while r < len(s):
            remaining.add(s[r])
            count[s[r]] -= 1

            if count[s[r]] == 0:
                remaining.discard(s[r])
            
            if not remaining:
                res.append(r - l + 1)
                l = r + 1
            
            r += 1
        
        return res


        
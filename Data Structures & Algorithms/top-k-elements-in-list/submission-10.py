class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        res = []
        for _ in range(k):
            max_num = max(freq, key=freq.get)
            res.append(max_num)
            freq[max_num] = -1  # Invalidate it for next iteration
        return res
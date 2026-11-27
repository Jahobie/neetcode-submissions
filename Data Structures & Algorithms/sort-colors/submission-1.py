class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        buckets = defaultdict(int)

        for num in nums:
            buckets[num] += 1
        
        for i in range(buckets[0]):
            nums[i] = 0
        
        for i in range(buckets[0], buckets[0] + buckets[1]):
            nums[i] = 1
        
        for i in range(buckets[0] + buckets[1], len(nums)):
            nums[i] = 2


        
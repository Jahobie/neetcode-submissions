class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0
        
        prefix_count = defaultdict(int)
        prefix_count[0] = 1
       
        current_sum = 0
        for i in range(len(nums)):
            current_sum += nums[i]
            target = current_sum - k
            res += prefix_count[target]

            prefix_count[current_sum] = prefix_count.get(current_sum, 0) + 1

        return res 

                

            


            


        
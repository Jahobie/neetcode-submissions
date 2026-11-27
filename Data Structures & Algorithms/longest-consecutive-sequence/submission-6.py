class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        '''
        1. add all numbers into a hash map O(n)

        2. traverse array again O(n)

        3. if num - 1 does not exist it is that start of a sequence

        4. if num -1 does exist map[num-1].append(num)

        5. count longest sequence in the end
        '''
        if not nums:
            return 0

        sequences = set()
        for num in nums:
            sequences.add(num)

        start = 0 
        longest = 0
        for i in range(len(nums)):
            max_length = 0
            if nums[i] - 1 not in sequences:
                start = nums[i]
                while start + 1 in sequences:
                    max_length += 1
                    longest = max(max_length, longest)
                    start += 1
            else:
                continue

        return longest + 1

        





        


        
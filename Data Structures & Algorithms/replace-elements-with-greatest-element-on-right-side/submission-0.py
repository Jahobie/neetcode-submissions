'''
[2,4,5,3,1,2]
            
            2
[2,4,5,3,1,-1]

'''

class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:


        next_max = arr[len(arr) - 1] # 2
        arr[len(arr) - 1] = -1 #  , -1
        curr_max = 0
        for i in range(len(arr) - 2, -1, -1):
            curr_max = max(arr[i], curr_max)
            arr[i] = next_max
            next_max = max(curr_max, next_max)

        return arr





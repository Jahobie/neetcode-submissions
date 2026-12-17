'''

[2,4,1,1,1,1]
 0 1 2 3 4 5
 2 1 3 2 1  

[2,4,1,1,1,1]
       2 1

nums=[2,1,1,1,1]
      0 1 2 3 4
      4 3 2 1

[3,3,0,0,1,0]
 0 1 2 3 4 5
         1 

'''

class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)

        jumps = 0
        curr_end = 0
        farthest = 0
        for i in range(n - 1):
            farthest = max(farthest, i + nums[i])
            if i == curr_end:
                jumps += 1
                curr_end = farthest
        
        return jumps




            


        
        


                 
                    
                
            






            

'''
[2, 4, 5, 6] [4, 4, 4, 7]

      4.5          4.5


[2 , 3 , 4 , 4,]  [5, 5, 6 ,7]

[2, 3, 4, 5, 6, 7]
'''

class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        total = len(nums1) + len(nums2)
        A, B = nums1, nums2
        half = total // 2
        if len(nums2) < len(nums1):
            A, B = B, A
        
        l,r  = 0, len(A) - 1
        while True:
            m = (l + r) // 2
            j = half - m - 2

            left1 = A[m] if m >= 0 else float('-inf')
            right1 = A[m + 1] if (m+1) < len(A) else float('inf')
            left2 = B[j] if j >= 0 else float('-inf')
            right2 = B[j + 1] if (j + 1) < len(B) else float('inf')

            if left1 <= right2 and left2 <= right1:
                if total % 2:
                    return min(right1, right2)
                
                return (max(left1, left2) + min(right1, right2)) / 2
            elif left1 > right2:
                r = m - 1
            else:
                l = m + 1


            

            
            








        


        
        
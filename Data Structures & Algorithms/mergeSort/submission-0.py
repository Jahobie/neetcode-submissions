# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value

class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        # Base case: A list of 1 or 0 elements is already sorted
        if len(pairs) <= 1:
            return pairs
        
        # Split the list into two halves
        mid = len(pairs) // 2
        lft = pairs[:mid]
        right = pairs[mid:]
        
        # Recursively sort both halves
        sorted_lft = self.mergeSort(lft)
        sorted_right = self.mergeSort(right)
        
        # Merge the sorted halves
        return self.merge(sorted_lft, sorted_right)
    
    def merge(self, lft: List[Pair], right: List[Pair]) -> List[Pair]:
        merged = []
        i = j = 0
        
        # Compare elements from both lists and append the smaller one
        while i < len(lft) and j < len(right):
            if lft[i].key <= right[j].key:  # Compare keys of Pair objects
                merged.append(lft[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
        
        # Append any remaining elements
        merged.extend(lft[i:])
        merged.extend(right[j:])
        
        return merged

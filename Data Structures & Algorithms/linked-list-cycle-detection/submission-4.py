# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if not head:
            return False
        curr = head

        seen = set()

        seen.add(curr)
        while curr is not None and curr.next not in seen:
            curr = curr.next
            seen.add(curr)

            if curr is None or curr.next == None:
                return False
        
        return True
        
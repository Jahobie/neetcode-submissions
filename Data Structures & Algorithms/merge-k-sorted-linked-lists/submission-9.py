# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists or len(lists) == 0:
            return None
        return self.divide(lists, 0, len(lists) - 1)


    def divide(self, lists, l, r):
        if l > r:
            return None
        if l == r:
            return lists[l]
        
        m = l + (r-l) // 2
        left = self.divide(lists, l, m)
        right = self.divide(lists, m+1, r)

        return self.merge(left,right)

    
    def merge(self, l1, l2):
        node = ListNode(0)
        l3 = node

        while l1 and l2:
            if l1.val <= l2.val:
                l3.next = l1
                l1 = l1.next
            else:
                l3.next = l2
                l2 = l2.next
            l3 = l3.next

        if l1:
            l3.next = l1
            l1 = l1.next
        if l2:
            l3.next = l2
            l2 = l2.next
        
        return node.next












        
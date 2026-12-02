# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        
        def conquer(l1, l2):
            head = dummy = ListNode()
            while l1 and l2:
                if l1.val < l2.val:
                    head.next = ListNode(l1.val)
                    l1 = l1.next
                else:
                    head.next = ListNode(l2.val)
                    l2 = l2.next
                head = head.next
            if l1:
                head.next = l1
            else:
                head.next = l2
            return dummy.next
        
        def divide(lists, l, r):
            if l > r:
                return None
            if l == r:
                return lists[l]
            mid = (l + r) // 2
            left = divide(lists, l, mid)
            right = divide(lists, mid + 1, r)
            return conquer(left, right)

        if not lists:
            return None
        return divide(lists, 0, len(lists) - 1)
        
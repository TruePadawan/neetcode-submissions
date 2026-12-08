# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeInBetween(self, list1: Optional[ListNode], a: int, b: int, list2: Optional[ListNode]) -> Optional[ListNode]:
        root = list1
        node = list1
        i = 0
        start = root
        end = root
        while node is not None:
            if i == a - 1:
                start = node
            if i == b + 1:
                end = node
            node = node.next
            i += 1
        
        start.next = list2
        node = list2
        while node is not None:
            if node.next is None:
                break
            node = node.next
        node.next = end
        return root
        
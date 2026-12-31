# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        tail = dummy

        ptr_1 = list1
        ptr_2 = list2

        while ptr_1 and ptr_2:
            if ptr_1.val > ptr_2.val:
                tail.next = ptr_2
                ptr_2 = ptr_2.next
            else:
                tail.next = ptr_1
                ptr_1 = ptr_1.next
            
            tail = tail.next

        if ptr_1:
            tail.next = ptr_1
        else:
            tail.next = ptr_2

        return dummy.next
        
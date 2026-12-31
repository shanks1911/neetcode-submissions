# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        curr = head
        while curr:
            length += 1
            curr = curr.next

        index = length - n

        if index == 0:
            return head.next

        rem_node = head
        prev = None

        while index > 0:
            prev = rem_node
            rem_node = rem_node.next
            index -= 1

        if index == 0:
            prev.next = rem_node.next

        return head
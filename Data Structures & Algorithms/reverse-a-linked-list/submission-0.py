# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        prev=None
        curr=head
        while curr:
            temp = curr.next   # Save the rest of the list
            curr.next = prev  # Reverse the actual pointer on the node
            prev = curr       # Move prev one step forward
            curr = temp # Move curr one step forward

        return prev

        
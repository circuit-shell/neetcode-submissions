# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        prev = None
        current = head

        while current:
            tempNextValue = current.next
            current.next = prev
            prev = current 
            current = tempNextValue

        

        return prev


# normal           inverted
# a.v = 1          a.v = 1
# a.n = $b         a.n = None

# b.v = 2          b.v = 2
# b.n = $c         b.n = $a

# c.v = 3          c.v = 3 
# c.n = None       c.n = $b
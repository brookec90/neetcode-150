# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        # init variables
        prev = None
        curr = head

        # traverse linked list
        while curr is not None:

            # save next node
            next_node = curr.next

            # reverse the current link
            curr.next = prev

            # move poiner forward
            prev = curr

            # move to the next unprocessed node
            curr = next_node

        # return new head
        return prev





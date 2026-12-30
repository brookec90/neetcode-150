# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        # temp starting node
        dummy = ListNode()
        # tail moves forward as we attach additional nodes
        tail = dummy

        # iterate through both lists
        # while l1 and l2 are vars are not zero
        while list1 is not None and list2 is not None:
            if list1.val < list2.val:
                # attach smaller node to our linked list
                tail.next = list1
                # move to next available node
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            # update tail as we have attached a new node
            tail = tail.next
        
        # find non-empty list
        if list1 is not None:
            tail.next = list1
        elif list2 is not None:
            tail.next = list2
        
        # return the merged list
        return dummy.next


        
        
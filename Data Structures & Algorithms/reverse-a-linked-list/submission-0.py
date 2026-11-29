# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        newlist=None
        while head!=None:
            v1=head.val
            newlist=ListNode(v1,newlist)
            head=head.next
        return newlist
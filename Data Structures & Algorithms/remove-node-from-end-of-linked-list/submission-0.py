# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        count=0
        current=head
        while current is not None:
            count+=1
            current=current.next
        fromfirst=count-n
        if fromfirst==0:
            return head.next
        newcurrent=head
        index=0
        while newcurrent is not None:
            if index==fromfirst-1:
                newcurrent.next=newcurrent.next.next
                break
            index+=1
            newcurrent=newcurrent.next
        return head
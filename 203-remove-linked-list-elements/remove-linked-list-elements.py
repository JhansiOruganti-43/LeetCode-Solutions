# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeElements(self, head, val):
        dh=ListNode(-1)
        dh.next=head
        cur_node= dh
        while cur_node.next!=None:
            if cur_node.next.val==val:
                cur_node.next=cur_node.next.next
            else:
                cur_node=cur_node.next
        return dh.next
        """
        :type head: Optional[ListNode]
        :type val: int
        :rtype: Optional[ListNode]
        """
        
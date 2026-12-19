from typing import Optional

# Definition for singly-linked list (already provided by LeetCode).
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:

  def mergeTwoLists(
      self, list1: Optional[ListNode], list2: Optional[ListNode]
  ) -> Optional[ListNode]:
    # Dummy node acts as a placeholder before the real head
    dummy = ListNode()
    curr = dummy

    # Compare nodes from both lists and attach the smaller one
    while list1 and list2:
      if list1.val <= list2.val:
        curr.next = list1
        list1 = list1.next
      else:
        curr.next = list2
        list2 = list2.next
      curr = curr.next

    # Attach whatever remains of the non-empty list
    curr.next = list1 if list1 else list2

    return dummy.next
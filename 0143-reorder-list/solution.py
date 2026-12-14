# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        second_half_head = slow.next
        slow.next = None
        second_half_head = self.reverse(second_half_head)

        first_half = head
        second_half = second_half_head

        new_head = ListNode(next=first_half)
        new_tail = new_head
        while first_half and second_half:
            first_half_tmp = first_half.next
            second_half_tmp = second_half.next
            
            new_tail.next = first_half
            new_tail = new_tail.next

            new_tail.next = second_half
            new_tail = new_tail.next
            
            first_half = first_half_tmp
            second_half = second_half_tmp

        while first_half:
            first_half_tmp = first_half.next
            new_tail.next = first_half
            new_tail = new_tail.next
            first_half = first_half_tmp
        
        return new_head.next

    def reverse(self, head):
        if not head:
            return head
        original_head = head
        while original_head.next:
            tmp = original_head.next.next
            original_head.next.next = head
            head = original_head.next
            original_head.next = tmp
        return head

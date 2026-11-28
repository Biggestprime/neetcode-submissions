# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        prev, curr = head, head
        count = 0
        collector = []
        while curr:
            count+=1
            if count == k:
                temp = curr.next
                curr.next = None
                collector.append(self.reverse(prev))
                prev, curr = temp, temp
                count = 0
            elif not curr.next:
                collector.append((prev, curr))
                prev = curr = None
                count = 0    
            else:
                curr = curr.next
            
        for i in range(len(collector) - 1):
            collector[i][1].next = collector[i+1][0]
        
        return collector[0][0]

    def reverse(self, head):
        prev, curr = None, head

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        return (prev, head)    
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        if not lists:
            return None

        # dummy points to head at all times
        dummy = ListNode(0)
        # use tail to point where new nodes go
        tail = dummy
        counter = 0
        # make heap out of the list heads
        min_heap = []
        for node in lists:
            if node:
                heapq.heappush(min_heap, (node.val, counter, node))
                counter += 1
        while min_heap:
            node_val, node_counter, node = heapq.heappop(min_heap)
            tail.next = node
            tail = tail.next

            if node.next is not None:
                heapq.heappush(min_heap, (node.next.val, counter, node.next))
                counter +=1


        return dummy.next

                



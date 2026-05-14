class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> ListNode:
        A, B = headA, headB
        while A != B:
            A = A.next if A else headB
            B = B.next if B else headA
        return A
# 这段代码的思路是使用两个指针A和B分别遍历两个链表headA和headB。
# 当A和B相遇时，说明找到了交点；
# 如果没有交点，最终A和B都会变成None。
# 通过在A和B遍历完各自链表后切换到另一个链表，可以确保它们在第二次遍历时会相遇于交点位置。
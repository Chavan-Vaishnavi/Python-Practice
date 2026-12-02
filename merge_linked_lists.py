class Node:
    def __init__(self, data): self.data = data; self.next = None

def merge(l1, l2):
    if not l1: return l2
    if not l2: return l1
    if l1.data < l2.data: l1.next = merge(l1.next, l2); return l1
    else: l2.next = merge(l1, l2.next); return l2

def printList(head):
    while head: print(head.data, end=" "); head = head.next
    print()

def createList():
    arr = list(map(int, input().split()))
    head = Node(arr[0]); curr = head
    for v in arr[1:]: curr.next = Node(v); curr = curr.next
    return head

print("List 1:"); l1 = createList()
print("List 2:"); l2 = createList()
print("Merged:"); printList(merge(l1, l2))

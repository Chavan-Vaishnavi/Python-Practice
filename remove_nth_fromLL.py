class Node:
    def __init__(self, val=0,next=None):
        self.val,self.next=val,next

# Input list
arr=list(map(int,input("Enter list: ").split()))
n=int(input("Enter n: "))

# Create linked list
head=cur=Node(arr[0])
for v in arr[1:]:
    cur.next=Node(v)
    cur=cur.next

# Remove nth from end
dummy=Node(0,head)
fast=slow=dummy
for _ in range(n): fast=fast.next
while fast.next:
    fast=fast.next
    slow=slow.next
slow.next=slow.next.next

# Print result
cur=dummy.next
while cur:
    print(cur.val,end=" ")
    cur=cur.next

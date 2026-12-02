def length_LL(head):
    cnt = 0
    while head:
        cnt += 1
        head = head.next
    return cnt

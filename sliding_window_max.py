from collections import deque

def sliding_window_max(nums, k):
    q = deque()
    res = []
    for i, n in enumerate(nums):
        while q and nums[q[-1]] < n:
            q.pop()
        q.append(i)
        if q[0] == i - k:
            q.popleft()
        if i >= k - 1:
            res.append(nums[q[0]])
    return res

arr = list(map(int, input("Enter array: ").split()))
k = int(input("Enter window size k: "))
print(sliding_window_max(arr, k))

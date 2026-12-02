arr = list(map(int, input().split()))

max_len = curr_len = 1

for i in range(1, len(arr)):
    if arr[i] == arr[i-1] + 1:
        curr_len += 1
        max_len = max(max_len, curr_len)
    else:
        curr_len = 1

print(max_len)

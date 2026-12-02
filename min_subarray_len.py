def min_subarray_len(target, arr):
    left = total = 0
    min_len = float('inf')
    for right, num in enumerate(arr):
        total += num
        while total >= target:
            min_len = min(min_len, right - left + 1)
            total -= arr[left]
            left += 1
    return 0 if min_len == float('inf') else min_len

arr = list(map(int, input("Enter array: ").split()))
target = int(input("Enter target sum: "))
print(min_subarray_len(target, arr))

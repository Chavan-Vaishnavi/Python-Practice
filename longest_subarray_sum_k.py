def longest_subarray_sum_k(arr, k):
    sums = {0:-1}
    max_len = curr_sum = 0
    for i, num in enumerate(arr):
        curr_sum += num
        if curr_sum - k in sums:
            max_len = max(max_len, i - sums[curr_sum - k])
        if curr_sum not in sums:
            sums[curr_sum] = i
    return max_len

arr = list(map(int, input("Enter array: ").split()))
k = int(input("Enter sum K: "))
print(longest_subarray_sum_k(arr, k))

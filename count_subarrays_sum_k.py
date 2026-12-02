def count_subarrays_sum_k(arr, k):
    sums = {0:1}
    curr_sum = result = 0
    for num in arr:
        curr_sum += num
        result += sums.get(curr_sum - k, 0)
        sums[curr_sum] = sums.get(curr_sum, 0) + 1
    return result

arr = list(map(int, input("Enter array: ").split()))
k = int(input("Enter K: "))
print(count_subarrays_sum_k(arr, k))

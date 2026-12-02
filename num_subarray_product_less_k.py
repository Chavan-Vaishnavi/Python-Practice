def num_subarray_product_less_k(arr, k):
    if k <= 1:
        return 0
    prod = 1
    left = result = 0
    for right, val in enumerate(arr):
        prod *= val
        while prod >= k:
            prod /= arr[left]
            left += 1
        result += right - left + 1
    return result

arr = list(map(int, input("Enter array: ").split()))
k = int(input("Enter K: "))
print(num_subarray_product_less_k(arr, k))

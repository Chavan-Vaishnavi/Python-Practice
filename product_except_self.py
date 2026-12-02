def product_except_self(nums):
    n = len(nums)
    res = [1]*n
    left = 1
    for i in range(n):
        res[i] *= left
        left *= nums[i]
    right = 1
    for i in reversed(range(n)):
        res[i] *= right
        right *= nums[i]
    return res

arr = list(map(int, input("Enter array elements separated by space: ").split()))
print(product_except_self(arr))

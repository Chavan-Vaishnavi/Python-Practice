def kth_largest(nums, k):
    nums.sort(reverse=True)
    return nums[k-1]

arr = list(map(int, input("Enter array: ").split()))
k = int(input("Enter k: "))
print(kth_largest(arr, k))

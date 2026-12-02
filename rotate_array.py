def rotate_array(nums, k):
    k %= len(nums)
    return nums[-k:] + nums[:-k]

arr = list(map(int, input("Enter array elements separated by space: ").split()))
k = int(input("Enter number of rotations: "))
print(rotate_array(arr, k))

def find_median_sorted_arrays(nums1, nums2):
    nums = sorted(nums1 + nums2)
    n = len(nums)
    if n % 2:
        return nums[n//2]
    else:
        return (nums[n//2-1] + nums[n//2])/2

nums1 = list(map(int, input("Enter first array: ").split()))
nums2 = list(map(int, input("Enter second array: ").split()))
print(find_median_sorted_arrays(nums1, nums2))

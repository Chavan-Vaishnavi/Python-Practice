def find_largest_peak(nums):
    peak = None
    for i in range(len(nums)):
        if (i==0 or nums[i-1]<nums[i]) and (i==len(nums)-1 or nums[i]>nums[i+1]):
            if peak is None or nums[i] > peak:
                peak = nums[i]
    return peak

arr = list(map(int, input("Enter array elements separated by space: ").split()))
print(find_largest_peak(arr))

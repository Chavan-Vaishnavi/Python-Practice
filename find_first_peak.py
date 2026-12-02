def find_first_peak(nums):
    for i in range(len(nums)):
        if (i==0 or nums[i-1]<nums[i]) and (i==len(nums)-1 or nums[i]>nums[i+1]):
            return nums[i]

arr = list(map(int, input("Enter array elements separated by space: ").split()))
print(find_first_peak(arr))

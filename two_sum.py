def two_sum(nums, target):
    lookup = {}
    for i, num in enumerate(nums):
        if target - num in lookup:
            return [lookup[target - num], i]
        lookup[num] = i

nums = list(map(int, input("Enter array elements separated by space: ").split()))
target = int(input("Enter target: "))
print(two_sum(nums, target))

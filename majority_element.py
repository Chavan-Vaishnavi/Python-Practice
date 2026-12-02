#Definition: A number that appears more than n/2 times in the array.

def majority_element(nums):
    count = {}
    for num in nums:
        count[num] = count.get(num, 0) + 1
        if count[num] > len(nums)//2:
            return num

arr = list(map(int, input("Enter array elements separated by space: ").split()))
print(majority_element(arr))

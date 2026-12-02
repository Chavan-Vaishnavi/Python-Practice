def house_robber(nums):
    prev = curr = 0
    for num in nums:
        prev, curr = curr, max(curr, prev+num)
    return curr

nums = list(map(int, input("Enter house values: ").split()))
print(house_robber(nums))

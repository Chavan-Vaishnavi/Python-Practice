def trap(height):
    if not height:
        return 0
    left, right = 0, len(height)-1
    left_max = right_max = 0
    water = 0
    while left < right:
        if height[left] < height[right]:
            left_max = max(left_max, height[left])
            water += max(0, left_max - height[left])
            left += 1
        else:
            right_max = max(right_max, height[right])
            water += max(0, right_max - height[right])
            right -= 1
    return water

arr = list(map(int, input("Enter elevation map: ").split()))
print(trap(arr))

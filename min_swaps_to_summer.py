#min swaps to make array even odd

# Input array size
n = int(input("Enter size of array: "))

# Input array as space-separated integers
arr = list(map(int, input("Enter array elements: ").split()))

def min_swaps_to_summer(arr):
    # Case 1: even numbers on left
    even_index = 0
    swaps_even_left = 0
    for i, val in enumerate(arr):
        if val % 2 == 0:
            swaps_even_left += i - even_index
            even_index += 1
    
    # Case 2: even numbers on right (odd on left)
    odd_index = 0
    swaps_even_right = 0
    for i, val in enumerate(arr):
        if val % 2 != 0:
            swaps_even_right += i - odd_index
            odd_index += 1
            
    return min(swaps_even_left, swaps_even_right)

print("Minimum swaps required:", min_swaps_to_summer(arr))

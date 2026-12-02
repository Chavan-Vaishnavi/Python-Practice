# Take manual input
arr = list(map(int, input("Enter array elements separated by space: ").split()))

# Create a full set from 0 to the maximum number
full_set = set(range(0, max(arr) + 1))

# Subtract existing numbers to get all missing numbers
missing = sorted(list(full_set - set(arr)))

print("Missing numbers are:", missing)

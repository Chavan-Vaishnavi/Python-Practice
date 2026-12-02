def max_consecutive_same(arr):
    if not arr:
        return 0

    max_count = 1
    count = 1

    for i in range(1, len(arr)):
        if arr[i] == arr[i - 1]:
            count += 1
            max_count = max(max_count, count)
        else:
            count = 1

    return max_count


arr = list(map(int, input("Enter array elements separated by space: ").split()))
print(max_consecutive_same(arr))

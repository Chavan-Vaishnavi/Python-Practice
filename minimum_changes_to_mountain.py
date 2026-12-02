def minimum_changes_to_mountain(arr):
    n = len(arr)
    lis = [1] * n
    lds = [1] * n

    # Longest Increasing Subsequence from left
    for i in range(n):
        for j in range(i):
            if arr[j] < arr[i]:
                lis[i] = max(lis[i], lis[j] + 1)

    # Longest Decreasing Subsequence from right
    for i in range(n - 1, -1, -1):
        for j in range(n - 1, i, -1):
            if arr[j] < arr[i]:
                lds[i] = max(lds[i], lds[j] + 1)

    # Find maximum mountain length
    max_mountain = 0
    for i in range(1, n - 1):
        if lis[i] > 1 and lds[i] > 1:
            max_mountain = max(max_mountain, lis[i] + lds[i] - 1)

    return n - max_mountain


# ---------------- MAIN ----------------
if __name__ == "__main__":
    # Read size of array
    n = int(input())
    # Read array elements dynamically
    arr = list(map(int, input().split()))
    # Print minimum changes
    print(minimum_changes_to_mountain(arr))

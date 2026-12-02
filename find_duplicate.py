def find_duplicate(arr):
    seen = set()
    for num in arr:
        if num in seen:
            return num
        seen.add(num)

arr = list(map(int, input("Enter array: ").split()))
print(find_duplicate(arr))
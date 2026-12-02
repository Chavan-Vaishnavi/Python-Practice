def remove_duplicates(arr):
    return list(dict.fromkeys(arr))

arr = list(map(int, input("Enter array: ").split()))
print(remove_duplicates(arr))

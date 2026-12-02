def second_largest(arr):
    unique = list(set(arr))
    unique.sort()
    return unique[-2]

arr = list(map(int, input("Enter array elements separated by space: ").split()))
print(second_largest(arr))
#print(arr[::-1])
def merge_sorted(a, b):
    return sorted(a + b)

a = list(map(int, input("Enter first sorted array: ").split()))
b = list(map(int, input("Enter second sorted array: ").split()))
print(merge_sorted(a, b))

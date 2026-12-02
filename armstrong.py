n = input("Enter a number: ")
digits = len(n)
total = 0

for d in n:
    total += int(d) ** digits

if total == int(n):
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")

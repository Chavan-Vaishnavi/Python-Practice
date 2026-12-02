from collections import Counter

s = input("Enter string: ")

count = Counter(s)

for ch in s:
    if count[ch] == 1:
        print(ch)
        break
else:
    print("No non-repeating character")

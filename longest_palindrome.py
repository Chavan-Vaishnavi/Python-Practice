def longest_palindrome(s):
    n = len(s)
    start = end = 0
    for i in range(n):
        for j in [i, i+1]:
            left, right = i, j
            while left >= 0 and right < n and s[left] == s[right]:
                left -= 1
                right += 1
            if right - left - 1 > end - start:
                start, end = left + 1, right
    return s[start:end]

s = input("Enter string: ")
print(longest_palindrome(s))

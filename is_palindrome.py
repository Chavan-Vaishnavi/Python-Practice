def is_palindrome(s):
    return s == s[::-1]

s = input("Enter string: ")
print(is_palindrome(s))

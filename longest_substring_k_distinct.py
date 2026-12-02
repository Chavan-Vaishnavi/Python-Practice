def longest_substring_k_distinct(s, k):
    count = {}
    left = max_len = 0
    for right in range(len(s)):
        count[s[right]] = count.get(s[right], 0) + 1
        while len(count) > k:
            count[s[left]] -= 1
            if count[s[left]] == 0:
                del count[s[left]]
            left += 1
        max_len = max(max_len, right - left + 1)
    return max_len

s = input("Enter string: ")
k = int(input("Enter K: "))
print(longest_substring_k_distinct(s, k))

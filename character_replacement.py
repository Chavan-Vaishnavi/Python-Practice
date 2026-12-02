def character_replacement(s, k):
    count = {}
    max_count = max_len = 0
    left = 0
    for right in range(len(s)):
        count[s[right]] = count.get(s[right], 0) + 1
        max_count = max(max_count, count[s[right]])
        if right - left + 1 - max_count > k:
            count[s[left]] -= 1
            left += 1
        max_len = max(max_len, right - left + 1)
    return max_len

s = input("Enter string: ")
k = int(input("Enter K: "))
print(character_replacement(s, k))

# Input string
s = input("Enter the string: ")

# Input k
k = int(input("Enter k: "))

def count_k_unique_substrings(s, k):
    n = len(s)
    substr_set = set()
    
    for i in range(n):
        char_count = {}
        for j in range(i, n):
            char_count[s[j]] = char_count.get(s[j], 0) + 1
            # If unique characters exceed k, break
            if len(char_count) > k:
                break
            if len(char_count) == k:
                substr_set.add(s[i:j+1])
    
    return len(substr_set)

print("Number of distinct substrings with exactly", k, "unique characters:", count_k_unique_substrings(s, k))

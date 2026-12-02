text = input(); pattern = input()
found = False
for i in range(len(text)-len(pattern)+1):
    if text[i:i+len(pattern)] == pattern:
        found = True
        break
print("Found" if found else "Not Found")

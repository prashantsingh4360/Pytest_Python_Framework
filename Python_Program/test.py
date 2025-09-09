string1="aabbcddbe"

# Count occurrences
for char in string1:
    char_count[char] = char_count.get(char, 0) + 1

# Find first non-repeating
for char in string1:
    if char_count[char] == 1:
        print(char)
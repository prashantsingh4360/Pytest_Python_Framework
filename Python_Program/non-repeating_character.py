def first_non_repeating_char(string1):
    char_count = {}

    # Count occurrences
    for char in string1:
        char_count[char] = char_count.get(char, 0) + 1

    # Find first non-repeating
    for char in string1:
        if char_count[char] == 1:
            return char

    return None

# Test
print(first_non_repeating_char("aabbcddbe"))  # Output: "c"
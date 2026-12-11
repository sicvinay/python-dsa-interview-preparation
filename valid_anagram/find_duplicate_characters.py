def find_duplicate_characters(text):
    char_count = {}
    duplicates = {}

    for char in text:
        if char in char_count:
            char_count[char] += 1
            duplicates[char] = char_count[char]
        else:
            char_count[char] = 1

    return duplicates


text = "programming"
print(find_duplicate_characters(text))


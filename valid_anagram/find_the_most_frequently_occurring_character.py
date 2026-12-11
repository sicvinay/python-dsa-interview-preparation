def find_most_frequent_character(text):
    char_count = {}
    for char in text:
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1
    return char_count



text = "Banana"
result = find_most_frequent_character(text)
print(f"{max(result, key=result.get)} : {max(result.values())}")

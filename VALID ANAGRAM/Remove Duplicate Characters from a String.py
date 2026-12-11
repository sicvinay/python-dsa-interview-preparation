def remove_duplicate_character(text):
    ls = list(text)
    result = []

    for char in ls:
        if char not in result:
            result.append(char)

    return ''.join(result)

text = "programming"
print(remove_duplicate_character(text))


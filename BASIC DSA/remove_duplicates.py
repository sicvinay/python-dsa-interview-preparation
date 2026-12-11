def remove_duplicates(text):
    ls = ""
    for char in text:
        if char not in ls:
            ls += char

    return ls

text = "programming"
print(remove_duplicates(text))
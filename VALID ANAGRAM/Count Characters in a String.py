def count_strings(text):
    string = {}
    for char in text:
        if char in string:
            string[char] = string[char] + 1
        else:
            string[char] = 1
    return string

text = "programming"

string = count_strings(text)

print(string)

def sub_string(text):
    ls = []
    for i in range(len(text)):
        for j in range(i+1,len(text)+1):
            ls.append(text[i:j])
    return ls



text = "abc"
print(sub_string(text))

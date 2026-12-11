def anagram(str1, str2):
    if len(str1)!=len(str2):
        return False
    else:
        return sorted(str1) == sorted(str2)


str1 = "listen"
str2 = "silent"
print(anagram(str1, str2))


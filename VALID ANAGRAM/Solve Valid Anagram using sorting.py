def Solve_valid_anagram_sorting(str1,str2):

    if len(str1)!=len(str2):
        return False
    return sorted(str1)==sorted(str2)

str1 = "anagram"
str2 = "nagaram"

print(Solve_valid_anagram_sorting(str1,str2))


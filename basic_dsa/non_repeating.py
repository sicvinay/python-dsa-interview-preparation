def non_repeating(text):
    seen = {}
    for ch in text:
        if ch in seen:
            seen[ch] = seen[ch] + 1

        else:
            seen[ch] = 1

    for key, value in seen.items():
        if value == 1:
            print(key)
            break



text = "swiss"
non_repeating(text)

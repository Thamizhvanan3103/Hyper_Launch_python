def char_count(s):
    result = {}
    for ch in s:
        result[ch] = result.get(ch, 0) + 1
    return result

print(char_count("banana"))

s = "computer language"

char_cnt={}
for char in s:
    char_cnt[char] = char_cnt.get(char, 0) + 1

for char in s:
    if char_cnt[char] == 1:
        print(char, end=' ')    

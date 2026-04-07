count = 0

for ch in "Eat":
    if ch.lower() in "aeiou":
        print(ch)
        count+=1

print("no of vowels", count)       
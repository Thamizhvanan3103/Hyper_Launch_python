def vowel_count():
    count=0
    for char in "hello world":
        if char.lower() in "aeiou":
         count+=1
    print(count)    

vowel_count()

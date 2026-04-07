def upper_count():

 s = "Hello World"
 count = sum(1 for ch in s if ch.isupper())
 print(count)

upper_count()
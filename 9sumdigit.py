      
def digit_sum():
    n = 123
    total = 0
    for char in str(n):
        total += int(char)
    print(total)

digit_sum()

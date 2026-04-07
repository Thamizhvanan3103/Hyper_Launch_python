def digital_root(n):
    while n>=10:
        n = sum(int(digit)for digit in str(n))
    return n

num = 9875
result=digital_root(num)
print("output",result)
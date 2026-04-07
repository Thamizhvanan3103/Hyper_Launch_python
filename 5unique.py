nums = [2, 3, 4, 3, 2]
unique = 0
for num in nums:
    unique ^= num  # XOR cancels out duplicates

print("Unique number:", unique)
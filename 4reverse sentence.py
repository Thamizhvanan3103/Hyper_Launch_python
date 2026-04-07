sentence = "Hello Python World"
sen=sentence.split()
reverse=[letter[::-1] for letter in sen]
output=' '.join(reverse)
print(reverse)

name=['A', 'B', 'C']
age=[25, 15, 28]
z=[]
for n,a in zip(name,age):
    if a>=18:
        z.append(n)
print(z)    
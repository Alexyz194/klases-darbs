a=[2,43,6,4,2,'Pēteris']
print(a)
print(a[1])
print(a[2], a[4])
b=[]
b=list()
print(a[2:5])#no 2. līdz 5. elementam neieskaitot 2 un 5
print(a[:4])#no sākuma līdz 4. elementam
print(a[2:])#no 2. elementa līdz beigām
for i in a:
    print(i)
print(f"Saraksta garums ir {len(a)}")
for i in range(len(a)):
    print(a[i])
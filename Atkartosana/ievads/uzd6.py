teksts="Ārā ir skaists laiks."
for i in teksts:
    print(i, end=",")

print()
print(teksts[:3])
print(teksts[4:6])
print(teksts.count("ai"))
print(len(teksts))
print(set(teksts))
sk=[2,5,3,2,3,22,4,5]
print(set(sk))
print(sk.count(2))
print(sk.index(5))
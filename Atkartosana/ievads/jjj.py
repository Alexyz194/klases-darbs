a=[3,54,34,6,43,3,5]
print(a)
a[2]=100# aizvieto jeb nomaina vertību
print(a)
a.append("Skola")# pievieno elementu saraksta beigās
print(a)
a.pop()#izņem pēdējo elementu (ir iespejams ari atgriest)
print(a)
a.pop(3)#izņem elementu ar noradito indeksa numuru
print(a)
a.insert(3, 'ievietots')#ievieto elementu noraditajā indeksa vietā
print(a)  
a.remove(43)#izņem elementu ar noradito vertibu
print(a)
print(6 in s)
print(100 in a)

del a[2]
print(a)
del a[2:4]
print(a)

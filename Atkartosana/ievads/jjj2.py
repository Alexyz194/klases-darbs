skaitli=[]
for i in range(5):
    skaitlis=int(input("Ievadi skaitli: "))
    skaitli.append(skaitlis)
print(f"Saraksts {skaitli}")
print(f"Saraksta pirmais elements ir {skaitli[0]}")
print(f"Saraksta pēdējais elements ir {skaitli[4]}")
summa=0
for skaitlis in skaitlis:
    summa=summa+skaitlis

import random

def spele():
    nejausais_skaitlis=random.randint(1,100)
    meginajumi=10
    print("Esmu iedomājies nejaušu skaitli no 1 līdz 100. Tavs uzdevums ir to atminēt ar 10 mēģinājumiem.")
    while meginajumi >0:
        print(f"Atlikušo mēģinājumu skaits: {meginajumi}")
        lietotaja_skaitlis=int(input("Ievadiet minējumu: "))
        meginajumi -=1
        if lietotaja_skaitlis>nejausais_skaitlis:
            print("Mans skaitlis ir mazāks")
        elif lietotaja_skaitlis<nejausais_skaitlis:
            print("Mans skaitlis ir lielāks")
        else:
            print(f"Apsveicu! Jūs uzminējāt! Pareiza atbilde ir {nejausais_skaitlis}!")
            break

        if meginajumi==0 and lietotaja_skaitlis !=nejausais_skaitlis:
            print(f"Jūs zaudējāt! Pareizais skaitlis {nejausais_skaitlis}!")
    spelet_atkal=input("Vai vēlaties spēlēt atkal? (j/n): ")
    if spelet_atkal.lower()=="j":
        spele()
                               





spele()

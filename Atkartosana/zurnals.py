prieksmeti=[]
atzimes=[]

def pievienot_priekšmetu():
    nosaukums=input("Ievadiet priekšmeta nosaukumu:").strip()
    if nosaukums in prieksmeti:
        print("Šis priekšmets jau ir sarakstā!")
        return
    while True:
        atz=input("Ievadiet vērtējumu: ")
        if 1<= int(atz) <=10:
           atzimes.append(atz) 
           break
        else:
            print("Vērtējums jābūt no 1 līdz 10!")

    prieksmeti.append(nosaukums)
    
    print("Priekšmets pievienots!")

def paradit_sarakstu():
    if len(prieksmeti)==0:
        print("Saraksts ir tukšs!")
        return
    print("\n===== Saraksta izvads =====") #\n - jauna rinda
    for i in range(len(prieksmeti)):
        print(f"{prieksmeti[i]} - {atzimes[i]}")
    print("===========================\n")

def aizvietot_atzimi():
    if len(prieksmeti)==0:
        print("Saraksts ir tukšs!")
        return    
    for i in range(len(prieksmeti)):
        print(f"Priekšmets - {prieksmeti[i]} ar Nr. {i}")
    indekss=int(input("Kuru priekšmeta numuru izvēlies? "))
    jauna_atzime=input("Ievadi jauno atzīmi: ")
    veca_atzime=atzimes[indekss]
    atzimes[int(indekss)]=jauna_atzime
    print(f"Priekšmeta {prieksmeti[indekss]} atzīme nomainīta no {veca_atzime} uz {jauna_atzime}.")

def dzest():
    if len(prieksmeti)==0:
        print("Saraksts ir tukšs!")
        return    
    for i in range(len(prieksmeti)):
        print(f"Priekšmets - {prieksmeti[i]} ar Nr. {i}")
    indekss=int(input("Kuru priekšmetu un atzīmi vēlies dzēst? "))
    prieksmets=prieksmeti[indekss]
    atzime=atzimes[indekss]
    del prieksmeti[indekss]
    del atzimes[indekss]
    print(f"Priekšmets {prieksmets} ar atzīmi {atzime} izdzēsts no saraksta.")

def statistika():
    if len(prieksmeti)==0:
        print("Saraksts ir tukšs!") # Aprēķinām vidējo atzīmi, maksimālo un minimālo atzīmi.
        return    
    max=int(atzimes[0])
    min=int(atzimes[0])
    


while True:
    print("\n===== Žurnāls =====\n")
    print("1 - Pievienot priekšmetu un atzīmi")
    print("2 - Parādīt sarakstu")
    print("3 - Statistika")
    print("4 - Dzēst priekšmetu")
    print("5 - Labot atzīmi")
    print("0 - Beigt")
    print("===================\n")

    izvele=input("Izvēlēties darbību:").strip()

    if izvele=="0":
        print("Paldies par darbu!")
        break
    if izvele=="1":
        pievienot_priekšmetu()
    if izvele=="2":
        paradit_sarakstu()
    if izvele=="5":
        aizvietot_atzimi()
    if izvele=="4":
        dzest()
    if izvele=="3":
        statistika()
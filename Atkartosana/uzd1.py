print("Šī programma aptēķina kustības vidējo ātrumu.")
while True:
    try:
        while True:
            laiks=float(input("Ievadi laiku (sekundēs) "))
            if laiks==0:
                print("Kļūda: Laiks nevar būt nulle.")
            elif laiks<0:
                print("Nepareiza ievade! Lūdzu, ievadi pozitīvus skaitļus.")
            else:
                break
        while True:
            attalums=float(input("Ievadi nobraukto attālumu (metros)"))
            if attalums<0:
                print ("Nepareiza ievade! Lūdzu, ievadi pozitīvus skaitļus.")
            else:
                break
        atrums=attalums/laiks
        print(f"Videjais ātrums: {atrums:.2f} m/s")
        break
    except ValueError:
        print("Kļūda! Lūdzu, ievadi skaitlisku vērtību.")
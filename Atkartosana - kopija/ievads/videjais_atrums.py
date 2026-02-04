print("Šī programma aprēķinās kustības vidējo ātrumu.")
while True:
    try:
        while True:
            laiks=float(input("Ievadi laiku (sekundēs) "))
            if laiks==0:
                print("Kļūda! Laiks nevar būt nulle. Lūdzu, ievadi derīgu laiku.")
            elif laiks<0:
                print("Kļūda! Laiks nevar būt negatīvs. Lūdzu, ievadi derīgu laiku.")
            else:
                break
        while True:
            attalums=float(input("Ievadies nobraukto attālumu (metros) "))
            if attalums<0:
                print("Kļūda! Attālums nevar būt negatīvs. Lūdzu, ievadi derīgu attālumu.")
            else:
                break    
        atrums=attalums/laiks
        print(f"Tavs vidējais ātrums ir {atrums:.2f} metri sekundē.")
        break
    except ValueError:
        print("Kļūda! Lūdzu, ievadi skaitlisku vērtību.")
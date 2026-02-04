print("Šī programma aprēķina trijstūra laukumu.")
while True:
    try:
        a=float(input("Ievadi trijstūra pamatnes garmumu(cm):"))
        b=float(input("Ievadi trijstūra augstumu(cm):"))
        Laukums=(a*b)/2
        if a<0:
            print("Kļūda! Pamatnes garums nevar būt negatīvs!")
        elif b<0:
            print("Kļūda! Augstums nevar būt negatīvs!")
        else:
            print("Ievadītais trijstūra pamatnes garums ir:",a,"cm")
            print("Ievadītais trijstūra augstums ir:",b,"cm")
            print("Trijstūra laukums ir:",Laukums,"cm²")
        break
    except ValueError:
        print("Trijstūra pamatnes garums un augstums var būt tikai skaitliskā vērtībā.")

#skolotaja variants

while True:
    try:
        while True:
            pamatne=float(input("Ievadiet trījstūŗa pamatnes garumu (cm): "))
            if pamatne<=0:
                print("Pamatnes garumam jābūt pozitīvam: ")
            else:
                break
        while True:                    
            augstums=float(input("Ievadiet trījstūra augstumu (cm): "))
            if augstums<=0:
                print("Augstuma garumam jābūt pozitīvam: ")
            else:
                break

        laukums=(pamatne*augstums)/2

        print(f"Trijstūra laukums ir {laukums}cm2: ")
        break
    except ValueError:
        print("Ievadiet skaitli: ")
print("Šī programma aprēķina taisnstūra laukumu. ")
while True:
    try:
        x=float(input("Ievadi taisnstūra garumu(cm):"))
        y=float(input("Ievadi taisnstūra platumu(cm):"))
        Laukums=x*y
        if x<0:
            print("Kļūda! Garums nevar būt negatīvs!")
        elif y<0:
            print("Kļūda! Platums nevar būt negatīvs!")
        else:
            print("Ievadītais taisnstūra platums ir:",y,"cm")
            print("Ievadītais taisnstūra garums ir:",x,"cm")
            print("Taisnstūra laukums ir:",Laukums,"cm²")
    except ValueError:
            print("Taisnsūra garums un platums var būt tikai skaitliskā vērtībā.")
            break
            


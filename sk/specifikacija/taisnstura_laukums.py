print("Taisnstūra laukuma aprēķināšana!")
while True:
    try:
        while True:
            garums = float(input("Ievadiet taisnstūra garumu (cm): "))
            if garums <= 0:
                print("Ievadīts negatīvs skaitlis!")
            else:
                break
        while True:
            platums = float(input("Ievadiet taisnstūra platumu (cm): "))
            if platums <= 0:
                print("Ievadīts negatīvs skaitlis!")
            else:
                break
        laukums=garums*platums
        print(f"Taisnstūra laukums ir {laukums}cm2.")
        break
    except ValueError:
        print("Nav ievadīts skaitlis!")
       
# Uzrakstīt programmu, kura zinot nobraukto attālumu 
# un tam patērēto laiku, aprēķina vidējo ātrumu
print("Šī programma aprēķinās kustības vidējo ātrumu")
while True:
    try:
        while True:
            attalums=float(input("Ievadiet nobraukto attālumu (m) "))
            if attalums<0:
                print("Nepareiza ievade. Ievadiet pozitīvu skaitli!")
            else:
                break
        while True:
            laiks=float(input("Ievadiet ceļā pavadīto laiku (s) "))
            if laiks==0:
                print("Kļūda! Laiks nedrīkst būt nulle")
            elif laiks<0:
                print("Laiks nedrīkst būt negatīvs skaitlis!")
            else:
                break
        atrums=attalums/laiks
        print(f"Vidējai ātrums: {atrums:.2f} m/s.")
        break
    except ValueError:
        print("Nepareiza ievade! Lietojiet tikai skaitļus!")

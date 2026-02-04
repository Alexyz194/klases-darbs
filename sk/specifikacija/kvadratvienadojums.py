#Uzrakstīt programmu, kura zinot koeficentu a,b,c vērtības, 
# aprēķina kvadrātvienādojuma diskriminantu.
# Papildināt programmu ar kvadrātvienādojuma sakņu aprēķināšanu.

print("Šī programma aprēķina kvadrātvienādojuma diskriminanta vērtību")
while True:
    try:
        a=float(input("Ievadiet koeficentu a="))
        b=float(input("Ievadiet koeficentu b="))
        c=float(input("Ievadiet koeficentu c="))

        d=b**2-4*a*c
        print(f"Diskriminanta vērtība ir {d:.2f}")
    except ValueError:
        print("Nepareiza ievade! Lietojiet tikai skaitļus!")
print("Šī programma aprēķina kvadrātvienādojuma risinājumus.")
while True:
    try:
        a=float(input("Ievadi a koeficientu: "))
        b=float(input("Ievadi b koeficientu: "))
        c=float(input("Ievadi c koeficientu: "))

        d=b**2-4*a*c
        print(f"Diskriminants ir {d:.2f}")
    except ValueError:
        print("Kļūda! Lūdzu, ievadi skaitlisku vērtību.")
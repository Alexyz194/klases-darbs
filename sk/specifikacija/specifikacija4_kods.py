# Funkcija, lai nolasītu un validētu lietotāja ievadi
def get_positive_number(prompt):
    while True:
        try:
            value = float(input(prompt))  # Mēģinām konvertēt ievadi uz decimālskaitli
            if value > 0:
                return value  # Atgriežam pozitīvo skaitli
            else:
                print("Ievadītajai vērtībai jābūt lielākai par 0. Mēģiniet vēlreiz.")
        except ValueError:
            print("Nepareiza ievade! Lūdzu, ievadiet skaitli.")

# Funkcija, lai aprēķinātu trijstūra laukumu
def calculate_triangle_area(base, height):
    return (base * height) / 2

# Galvenā programma
def main():
    print("Trijstūra laukuma kalkulators")
    print("----------------------------")

    # Nolasām un validējam lietotāja ievadi
    base = get_positive_number("Ievadiet trijstūra pamatnes garumu (cm): ")
    height = get_positive_number("Ievadiet trijstūra augstumu (cm): ")

    # Aprēķinām laukumu
    area = calculate_triangle_area(base, height)

    # Parādām rezultātu
    print(f"\nTrijstūra laukums ir: {area:.2f} cm²")

# Palaižam programmu
if __name__ == "__main__":
    main()

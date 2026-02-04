def paradit(pl):
    if not pl:
        print("Playlist ir tukšs")
        return
    for i in range(len(pl)):
        print(f"{i+1}. {pl[i]}")

def pievienot(pl):
    dziesma=input("Ievadiet dziesmas nosaukumu: ")
    pl.append(dziesma)
    print(f"Pievieno dziesma {dziesma}")

def ievietot(pl):
    nos=input("Ievadiet dziesmas nosaukumu: ")
    indeks=int(input(f"Ievadiet dziesmas indeksu(pozīciju) (intervālā 1-{len(pl)}): "))
    pl.insert(indeks-1,nos)

def dzest_pec_nosaukuma(playlist):
    nos=input("Ievadiet dziesmas nosaukumu: ")
    if nos in playlist:
        playlist.remove(nos)
        print(f"Izdzēsta: {nos}")
    else:
        print("Šādas dziesmas nav!")

def dzest_pec_indeksa(pl):
    indeks=int(input(f"Ievadiet dziesmas indeksu (intervālā 1-{len(pl)}): "))
    if 1<=indeks<=len(pl):
        dziesma=pl[indeks-1]
        pl.pop(indeks-1)
        print(f"Izdzēsta: {dziesma}")
    else:
        print("Kļūda, nav derīgs indeks")

def statistika(pl):
    
    print(f"Kopējais dziesmu skaits {len(pl)}")
    print(f"Saraksta pirmā dziesma ir: {pl[0]} ")
    print(f"Saraksta pēdējā dziesma ir {pl[-1]}")

def notirit(pl):
    pl.clear()
    print("Playlist ir tukšs!")

def sakartot(pl):
    pl.sort()
    print("Playlist sakārtots alfabētiskā kārtībā!")




playlist = ["Halo", "Believer", "Shape of You"]

while True:
    print("\n===== Playlist pārvaldnieks =====")
    print("1 - Parādīt playlist")
    print("2 - Pievienot dziesmu (append)")
    print("3 - Ievietot dziesmu (insert)")
    print("4 - Dzēst pēc nosaukuma (remove)")
    print("5 - Dzēst pēc numura (pop)")
    print("6 - Statistika (len, pirmā, pēdējā)")
    print("7 - Notīrīt visu (clear)")
    print("8 - Sakārtot alfabētiskā kārtībā (sort)")
    print("0 - Beigas")

    izvele=input("Izvēlies darbību: ").strip()

    if izvele == "1":
        paradit(playlist)
    elif izvele == "2":
        pievienot(playlist)
    elif izvele == "3":
        ievietot(playlist)
    elif izvele == "4":
        dzest_pec_nosaukuma(playlist)
    elif izvele == "5":
        dzest_pec_indeksa(playlist)
    elif izvele == "6":
        statistika(playlist)
    elif izvele == "7":
        playlist.clear()
        print("Playlist tukšs!")
    elif izvele == "8":
        playlist.sort()
        print("Playlist sakārtots alfabētiskā kārtībā!")
    elif izvele == "0":
        print("Programma darbu beidza!")
        break
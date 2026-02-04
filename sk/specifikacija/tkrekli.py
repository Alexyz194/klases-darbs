def pasuti_tkreklus(skaits, apdruka, piegade):
    if apdruka.upper()=="TEKSTS":#upper() pārvērš par lielajiem burtiem
        krekla_cena=5
    elif apdruka.upper()=="ZIME":
        krekla_cena=7
    elif apdruka.upper()=="FOTO":
        krekla_cena=20
    else:
        return "Ievadīta nereiza apdruka"
    
    summa=skaits*krekla_cena

    if piegade==True and summa<50:
        summa +=15 #vai summa= summa+15 

    if summa>100:
        summa *=(100-5)/100
    
    return f"Par {skaits} T-krekliem ar apdruku {apdruka} un piegādi jāmaksā {summa}EUR"

############################
skaits=int(input("Cik kreklus pasūtīsiet? "))
apdruka=input("Izvēlieties apdrukas veidu (TEKSTS, ZIME, FOTO):")
pieg=input("Vai vajadzīga piegāde (j/n):")
if pieg.lower()=="j":
    piegade=True
else:
    piegade=False


print(pasuti_tkreklus(skaits, apdruka, piegade))

#apmaksai=pasuti_tkreklus(skaits, apdruka, piegade)

#print(f"Par {skaits} T-krekliem ar apdruku {apdruka} un piegādi jāmaksā {apmaksai}EUR")
#print(pasuti_tkreklus(5,"TEKSTS",False))
#print(pasuti_tkreklus(6,"FOTO",True))
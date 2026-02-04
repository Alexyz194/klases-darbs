def pasuti_tkreklu(skaits, apdruka, piegade):
    if apdruka.upper()=="TEKSTS":      #.upper parverš par lielajiem burtiem.
        krekla_cena=5
    elif apdruka.upper()=="LOGO":
        krekla_cena=7
    elif apdruka.upper()=="FOTO":
        krekla_cena=20
    else:
        return "Ievadīta nepareiza apdruka"

    summa=skaits*krekla_cena

    if piegade==True and summa<50:
        summa +=15
    
    if summa>=100:
        summa *=(100-5)/100  #atlaide 5%

    return summa

########################
skaits=int(input("Cik kreklus pasūtīsiet? "))
apdruka=input("Izēlies apdrukas veidu (TEKSTS/LOGO/FOTO):")
pieg=input("Vai vajadzīga piegāde? (j/n):")
if pieg.lower()=="j":
    piegade=True
else:
    piegade=False

apmaksai=pasuti_tkreklu(skaits, apdruka, piegade)

print(f"Par {skaits} T-krekliem ar apdruku '{apdruka}' un piegādi kopā jāmaksā: {apmaksai} EUR")

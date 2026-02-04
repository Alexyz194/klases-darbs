#Pieprasa ievadīt divus skaitļus un terminālī izvada 
# pirmā skaitļa dalījumu ar otro skaitli.
skaitlis1=int(input("Ievadiet pirmo skaitli "))
skaitlis2=int(input("Ievadiet otro skaitli ") )
#dalijums=skaitlis1/skaitlis1
if skaitlis2==0:
    print("Dalīšana ar nulli nav iespējama")
else:
    print(f"Skaitļa {skaitlis1} dalījums ar {skaitlis2} ir {skaitlis1/skaitlis2}")
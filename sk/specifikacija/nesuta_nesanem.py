def izdruka(garums):
    for sk in range(garums):
        print("*",end="")
    
#programmas sākums
teksts=input("Ievadiet tekstu ")
teksta_garums=len(teksts)
izdruka(teksta_garums)
print("\n",teksts)
izdruka(teksta_garums)
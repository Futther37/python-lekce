cena = int(input("zadej cenu: "))
pocet = int(input("zadej počet: "))



def soucet_ceny(cena, pocet):
    return cena * pocet

def sleva(celkem):
    if celkem >= 500:
        return celkem * 0.9
    else:
        return celkem

dohromady = soucet_ceny(cena, pocet)

cena_sleva = sleva(dohromady)    

print("výsledná sleva: ", cena_sleva)
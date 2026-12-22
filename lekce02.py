jidla = ["pizza", "kebab", "burger", "salat"]

print(jidla)
print(jidla[0])
print(jidla[2])

jidla.append("rizek")
print(jidla)
print("počet jídel v menu je:", len(jidla))


for jidlo in jidla:
    print("V menu je:", jidlo)

x = 0

while x != 1:
    objednavka = input("co si chceš objednat?")
    if objednavka in jidla:
        print("objednal sis", objednavka)
        x = 1
    else:
        print("toto není v menu, vyber si jídlo z menu")
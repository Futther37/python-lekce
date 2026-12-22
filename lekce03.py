menu = {
    "pizza": 250,
    "kebab": 150,
    "burger": 200,
    "salat": 120,
    "rizek": 180,
}


print("Naše menu:")
for jidlo, cena in menu.items():
    print(jidlo, "-", cena, "Kč")

x = 0

while x != 1: 
    objednavka = input("Co si chceš objednat? ").strip().lower()

    if objednavka in menu:
        pocet = int(input("zadej počet kusů: "))
        while pocet < 1:
            pocet = int(input("zadej kladný počet kusů "))
        x = 1
    else:
        print("toto není v menu!")

celkem = menu[objednavka] * pocet

print("celková cena je:", celkem, "objednal sis:", pocet,"x", objednavka)


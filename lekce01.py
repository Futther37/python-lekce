jmeno = input("jak se jmenuješ? ")
jidlo = input("Co si objednáš? ")
cena = int(input("kolik stojí jeden kus? "))
pocet = int(input("Kolik kusů chceš? "))

while pocet <= 0:
    print("Musí být kladné celé číslo")
    pocet = int(input("Kolik kusů chceš? "))

celkem = cena * pocet

if celkem >= 500:
    sleva = celkem * 0.1
    celkem = celkem - sleva
    print("získal jsi slevu:", sleva, "Kč")
else:
    print("Sleva se na tento nákup nevztahuje")

if celkem < 300:
    celkem += 49
    print("Cena za dopravu je 49 Kč")
else:
    print("Doprava je zdarma")





print(jmeno, "si objednal:", jidlo)
print("celkem:", celkem, "Kč")
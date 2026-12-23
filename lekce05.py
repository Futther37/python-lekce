import sqlite3



menu = {
    "pizza": 250,
    "kebab": 150,
    "burger": 200,
    "salat": 120,
    "rizek": 180,
}

kosik = []


def nacti_pocet():
    while True:
        try: 
            pocet = int(input("zadej počet kusů: "))
            if pocet > 0:
                return pocet
            else:
                print("počet musí být větší než 0")

        except ValueError:
            print("toto není číslo, zkus znovu.")

def uloz_do_databaze(kosik):
    spojeni = sqlite3.connect("restaurace.db")
    kurzor = spojeni.cursor()
    kurzor.execute("""
    CREATE TABLE IF NOT EXISTS objednavky (
        id INTEGER PRIMARY KEY,
        jidlo TEXT,
        pocet INTEGER,
        cena INTEGER
    )
    """)    

    for jidlo, pocet, cena in kosik:
        kurzor.execute("INSERT INTO objednavky (jidlo, pocet, cena) VALUES (?, ?, ?)", (jidlo, pocet, cena))
    spojeni.commit()
    print("Objednavka ulozena do databaze")
    spojeni.close()


def vypis_trzby():
    spojeni = sqlite3.connect("restaurace.db")
    kurzor = spojeni.cursor()
    kurzor.execute("SELECT SUM(pocet * cena) FROM objednavky")
    trzby = kurzor.fetchone()[0]
    print(f"Celkove trzby ze vsech objednavek: {trzby} Kc")
    spojeni.close()


print("Naše menu:")
for jidlo, cena in menu.items():
    print(jidlo, "-", cena, "Kč")



    


while True:
    while True:
        objednavka = input("Co si chceš objednat? ").strip().lower()

        if objednavka in menu:
            pocet = nacti_pocet()
            cena = menu[objednavka]
            break
        else:
            print("toto není v menu!")

    kosik.append((objednavka, pocet, cena))

    pokracovat = input("chceš pokračovat?\nAno x Ne?\n").strip().lower()

    if pokracovat == "ne":
        break


celkem = 0

print("--- Účtenka ---")
for jidlo, pocet, cena in kosik:
    celkem += menu[jidlo] * pocet
    print(f"{pocet} x {jidlo} = {cena * pocet} Kč")

print(f"Celkem: {celkem} Kč")

with open("uctenka.txt", "w", encoding="utf-8") as soubor:
    soubor.write("--- Účtenka ---\n")

    for jidlo, pocet, cena in kosik:
        soubor.write(f"{pocet} x {jidlo} = {cena * pocet} Kč\n")

    
    soubor.write(f"Celkem: {celkem} Kč\n")


uloz_do_databaze(kosik)
vypis_trzby()
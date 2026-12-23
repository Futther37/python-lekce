import sqlite3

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

#kurzor.execute("INSERT INTO objednavky (jidlo, pocet, cena) VALUES (?, ?, ?)", ("pizza", 2, 250))
#kurzor.execute("INSERT INTO objednavky (jidlo, pocet, cena) VALUES (?, ?, ?)", ("kebab", 1, 150))
spojeni.commit()

kurzor.execute("SELECT * FROM objednavky WHERE jidlo = ?", ("pizza",))
print("Jen pizza:", kurzor.fetchall())

kurzor.execute("SELECT SUM(pocet * cena) FROM objednavky")
print("Celkove trzby:", kurzor.fetchone()[0], "Kc")

kurzor.execute("SELECT jidlo, SUM(pocet) FROM objednavky GROUP BY jidlo")
print("Prodano kusu:", kurzor.fetchall())

spojeni.close()
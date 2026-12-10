# Cvičení 3 – Metody a self
# Doplň kód pod zadání a soubor spusť (Run).

# Napiš třídu Ukol pro seznam úkolů:
#    - __init__ dostane název úkolu. Nový úkol není hotový, takže
#      atribut hotovo je na začátku False. Ten nepřichází z parametru,
#      __init__ ho nastaví sám,
#    - metoda splnit označí úkol jako hotový,
#    - metoda vypis vypíše úkol s [x], když je hotový, jinak s [ ].
#
#    Vytvoř tři úkoly, jeden splň a všechny vypiš:
#
#      [ ] nakoupit
#      [x] zavolat babičce
#      [ ] uklidit kuchyň

class Ukol:
    def __init__(self, nazev):
        self.nazev = nazev
        self.hotovo = False

    def splnit(self):
        self.hotovo = True

    def vypis(self):
        check = "x" if self.hotovo else " "
        print(f"[{check}] {self.nazev}")

ukol1 = Ukol("nakoupit")
ukol2 = Ukol("zavolat babičce") 
ukol3 = Ukol("uklidit kuchyň")
ukol2.splnit()  
ukol1.vypis()
ukol2.vypis()
ukol3.vypis()

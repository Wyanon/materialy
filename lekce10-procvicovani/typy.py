


class Osoba:
    def __init__(self, jmeno, datum, pohlaví, hmotnost):
        self.jmeno = jmeno.capitalize()
        self.datum_narození = datum
        self.pohlaví = pohlaví
        self.hmotnost = hmotnost
    def predstaveni(self):
        print(f"Jmenuji se {self.jmeno}, narodil jsem se {self.datum_narození}, jsem {self.pohlaví} a vážím {self.hmotnost} kg.")
    def priber(self, prirustek):
        if prirustek > 0:
            self.hmotnost += prirustek
        else:
            print("Pro snizeni pouzij metodu zhubni.")
        def vaha(self, jednotky):
            if jednotky == "kg":
                return self.hmotnost / 1000
            elif jednotky == "g":
                return self.hmotnost
            else:
                print("Neznam jednotku. Pouzij 'kg' nebo 'g', vracim gramy.")
                return self.vaha("g")
            return self.hmotnost / 1000
        
        self.hmotnost += prirustek
    def zvaz(self):
        print(f"{self.jmeno} váží {self.hmotnost} gramu.")

platon = Osoba("Platon", "21.1,2025", "muž", 3770)
alexandr = Osoba("Alexandr", "24.1,2024", "muž", 3670)
print(platon.jmeno)
print(alexandr.jmeno)
platon.predstaveni()
alexandr.predstaveni()
platon.priber(2000)
platon.zvaz()
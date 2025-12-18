class CardSTB:
    def __init__(self, nume, calatorii, credit):
        self.nume = nume
        self.calatorii = calatorii
        self.credit = credit

    def validare_cu_calatorii(self):
        self.calatorii -= 1
        print(f"Sa dedus 1 calatorie din {self.calatorii + 1}.")
        print(f"Mai ai {self.calatorii}!")

    def validare_cu_credit(self):
        self.credit -= 3
        print(f"Sa dedus 3 credite din {self.credit + 3}.")
        print(f"Mai ai {self.credit}!")
    
    def incarcare_credit(self, nr_credit):
        if nr_credit <= 0:
            print("Introduceti o suma valida")
            return
        self.credit += nr_credit
        print(f"S-au adaugat {nr_credit} credite!")
        print(f"Mai ai {nr_credit}!")
        
    def incarcare_calatorii(self, nr_calatorii):
        if nr_calatorii <= 0:
            print("Introduceti o suma valida")
            return
        self.calatorii += nr_calatorii
        print(f"S-au adaugat {nr_calatorii} calatorii!")
        print(f"Mai ai {nr_calatorii}!")
        
    
nume_cal = input("Introduceti numele titularului:\n")

if not nume_cal:
    card = CardSTB("Nenominal", 0, 0)
    print(f"Bun venit {card.nume}!")
else:
    card = CardSTB(nume_cal, 0, 0)
    print(f"Bun venit {card.nume}!")

comanda = input("Introduceti comanda(INCARCARE/UTILIZARE) sau EXIT pentru a iesi:\n")

while comanda != "EXIT":
    if comanda == "INCARCARE":
        comanda2 = input("Ce doriti sa incarcati(CALATORII/CREDITE):\n")
        if comanda2 == "CALATORII":
            suma = int(input("Cat doriti:\n"))
            card.incarcare_calatorii(suma)
        elif comanda2 == "CREDITE":
            suma = int(input("Cat doriti:\n"))
            card.incarcare_credit(suma)
    elif comanda == "UTILIZARE":
        if card.calatorii <= 0:
            print("Nu ai suficiente calatorii. O sa utilizam credite")
            card.validare_cu_credit() if card.credit >= 3 else print("Nu ai suficiente credite!")
        else:
            card.validare_cu_calatorii()

    comanda = input("Introduceti comanda(INCARCARE/UTILIZARE) sau EXIT pentru a iesi:\n")
            
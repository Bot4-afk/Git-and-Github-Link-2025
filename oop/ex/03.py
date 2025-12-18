class Account:
    def __init__(self, bani, name):
        self.balanta = bani
        self.account_name = name

    def withdraw(self, scoate_bani):
        if scoate_bani <= 0:
            return "Nimic nu sa intamplat"
        elif self.balanta == 0:
            return "Nu se pot scoate bani fara nicio balanta!"
        
        if self.balanta - scoate_bani < 0:
            return f"Nu puteti scoate {scoate_bani}$. Fonduri insuficiente!"
        else:
            self.balanta -= scoate_bani
            return f"Sa scos din contul {self.account_name} suma de: {scoate_bani}$"
    
    def add_money(self, adauga_bani):
        if adauga_bani <= 0:
            print("Nimic nu sa intamplat")
            return
        
        self.balanta += adauga_bani
        return f"Sa adaugat in contul {self.account_name} suma de: {adauga_bani}$"
    
    def show_balance(self):
        return f"Balanta curenta in contul {self.account_name}: {self.balanta}$"


print("Bun venit la Banca noastra!")
name = input("Spuneti cum sa numim contul dumneavoastra: ")
while not name.isalpha() or len(name) == 0:
    name = input("Introduceti numele din nou: ")

name = name.capitalize()

print(f"Suntem incantati sa va cream contul, {name}!")

suma_initiala = input("Adaugati o suma initiala(Daca este cazul): ")
while not suma_initiala.isnumeric():
    suma_initiala = input("Introduceti o suma valida: ")
if int(suma_initiala) > 0:
    cont = Account(int(suma_initiala), name)
else:
    cont = Account(0, name)
print(f"Contul dumneavoastra: {f"{suma_initiala}" if int(suma_initiala) > 0 else "0"}$")
comanda_atm = input("Scrieti in consola comanda dorita din: ADD (Pt. a adauga bani), WITHDRAW (Pt. a scoate bani), SHOW_BALANCE (Pt. a arata balanta contului). Ca sa iesiti tastati: EXIT \n Comanda dumneavoastra: ")

while comanda_atm != "EXIT":
    if comanda_atm.upper() == "WITHDRAW":
        suma = int(input("Introduceti suma: "))
        print(cont.withdraw(suma))
    elif comanda_atm.upper() == "SHOW_BALANCE":
        print(cont.show_balance())
    elif comanda_atm.upper() == "ADD":
        suma = int(input("Introduceti suma: "))
        print(cont.add_money(suma))

    comanda_atm = input("Scrieti in consola comanda dorita din: ADD (Pt. a adauga bani), WITHDRAW (Pt. a scoate bani), SHOW_BALANCE (Pt. a arata balanta contului). Ca sa iesiti tastati: EXIT \n Comanda dumneavoastra: ")

print("Multumim pt. utilizarea serviciilor noastre!")
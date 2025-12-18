clienti_luni = int(input("Introduceti nr. de clienti pentru Luni: "))
clienti_marti = int(input("Introduceti nr. de clienti pentru Marti: "))
clienti_miercuri = int(input("Introduceti nr. de clienti pentru Miercuri: "))
clienti_joi = int(input("Introduceti nr. de clienti pentru Joi: "))
clienti_vineri = int(input("Introduceti nr. de clienti pentru Vineri: "))
clienti_sambata = int(input("Introduceti nr. de clienti pentru Sambata: "))
clienti_duminica = int(input("Introduceti nr. de clienti pentru Duminica: "))


numar_total_clienti = clienti_luni + clienti_marti + clienti_miercuri + clienti_joi + clienti_vineri + clienti_sambata + clienti_duminica
nr_clienti_zile_lucratoare = clienti_luni + clienti_marti + clienti_miercuri + clienti_joi + clienti_vineri
nr_clienti_weekend = clienti_sambata + clienti_duminica

print(f"Numarul de clienti in zilele lucratoare este: {nr_clienti_zile_lucratoare}")
print(f"Numarul de clienti in weeekend este: {nr_clienti_weekend}")

if clienti_duminica > clienti_sambata:
    print("Numarul de clienti de Duminica este mai mare decat numarul de clienti de Sambata.")
else:
    print("Numarul de clienti de Duminica NU este mai mare decat numarul de clienti de Sambata.")

if nr_clienti_zile_lucratoare > nr_clienti_weekend:
    print("Numarul de clienti in zilele lucratoare este mai mare decat numarul de clienti in weekend")
else:
    print("Numarul de clienti in zilele lucratoare NU este mai mare decat numarul de clienti in weekend")

if nr_clienti_weekend > 500 or numar_total_clienti > 1000:
    print("A fost o saptamana de succes!")
else:
    print("Nu a fost o saptamana prea buna...")
def media_lista_lunga(lista):
    if not lista:
        return "Adauga un element in lista!!"
    medie_l = 0

    for elm in lista:
        medie_l += elm

    return medie_l / len(lista)

def media_lista_scurta(lista):
    if not lista:
        return "Adauga un element in lista!!"
    
    return sum(lista) / len(lista)


lista = [10, 2, 30, 50, 300, 10]


print(media_lista_lunga(lista))
print(media_lista_scurta(lista))
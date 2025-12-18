def min_max_list(lista):
    if lista:
        el_max = lista[0]
        el_min = lista[0]
        for el in range(1, len(l)):
            if el_max < lista[el]:
                el_max = lista[el]
            elif el_min > lista[el]:
                el_min = lista[el]
        return el_max, el_min
    else:
        return "Adauga un element in lista"


l = [1, 2]

print(min_max_list(l))
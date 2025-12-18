sir1 = [1, 2, 3]
sir2 = [4, 5, 6, 2]
sir_suma = []

if len(sir1) == len(sir2):
    for i in range(len(sir1)):
        sir_suma.append((sir1[i] + sir2[i]))
    print(sir_suma)
elif len(sir1) > len(sir2):
    for i in range(len(sir2)):
        sir_suma.append((sir1[i] + sir2[i]))
    sir_suma.append(sir1[len(sir1) - 1])
    print(sir_suma)
else:
    for i in range(len(sir1)):
        sir_suma.append((sir2[i] + sir1[i]))
    sir_suma.append(sir2[len(sir2) - 1])
    print(sir_suma)

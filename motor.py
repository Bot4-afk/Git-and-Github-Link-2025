class Motor:

    def __init__(self, putere, serie, distanta):
        self.__putere = putere
        self.__serie = serie
        self.__distanta = distanta

    @property
    def putere(self):
        return self.__putere
    
    @putere.setter
    def putere(self, new_value):
        if type(new_value) == int and new_value > 0:
            self.__putere = new_value

    @property
    def distanta(self):
        return self.__distanta
    
    @property
    def serie(self):
        return self.__serie
    
    def __str__(self):
        return f"Motorul cu seria '{self.serie}' are {self.putere} CP si a fost utilizata pentru {self.distanta} km"
    
    def __int__(self):
        return self.distanta
    
    def __add__(self, value:int):
        self.__distanta += value
        return self
    

class Consumabil:
    def __init__(self, consum_100km):
        self.consum_100km = consum_100km

    @property
    def consum_100_km(self):
        return self.__consum_100km


class MotorElectric(Motor, Consumabil):
    def __init__(self, putere, serie, distanta, capacitate_rezervor, consum_km):
        self.__capacitate_rezervor = capacitate_rezervor
        self.__consum_km = consum_km
        super().__init__(putere, serie, distanta)

    @property
    def capacitate_rezervor(self):
        return self.__capacitate_rezervor
    
    @property
    def consum_km(self):
        return self.__consum_km
    
    
class MotorBenzina(Motor, Consumabil):
    def __init__(self, putere, serie, distanta, capacitate_rezervor, consum_100km):
        self.__capacitate_rezervor = capacitate_rezervor
        self.__consum_100km = consum_100km
        super().__init__(putere, serie, distanta)
    
    @property
    def capacitate_rezervor(self):
        return self.__capacitate_rezervor
    
    



if __name__ == "__main__":
    # masina = MotorElectric(putere=100, serie="asd", distanta=5)
    # print(masina.info_baterie())

    masina = MotorBenzina(putere=100, serie="asd", distanta=500, capacitate_rezervor=100, consum_100km=10)
    

    # masina += 20
    # print(masina)
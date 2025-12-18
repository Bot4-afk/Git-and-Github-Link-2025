class TimeConverter:
    def __init__(self, hours, minutes):
        self.__total_minutes = hours * 60 + minutes

    def __str__(self):
        return f"{self.minutes // 60}h:{self.minutes % 60}m"
    
    def __int__(self):
        return self.minutes
    
    def __eq__(self, value):
        return self.minutes == value.minutes
    
    def __iadd__(self, value:int):
        self.__total_minutes += value
        return self
    
    def __isub__(self, value:int):
        self.__total_minutes -= value
        return self
    
    def __add__(self, value:TimeConverter):
        self.minutes += value
        return self

    def __sub__(self, value:TimeConverter):
        self.minutes -= value
        return self

    @property
    def minutes(self):
        return self.__total_minutes

t1 = TimeConverter(2, 30)
t2 = TimeConverter(1, 40)



# print(t1 - t2)
print(t2 == t1)

t1 += 10
print(t1)

t1 -= 10
print(t1)


class TimeConverter:
    def __init__(self, hours, minutes):
        self.minutes = minutes
        self.hours = hours

    def to_minutes(self):
        time_minutes = self.minutes + self.hours * 60
        return time_minutes
    
    def to_hours(self):
        time_hours = self.hours + self.minutes // 60
        return time_hours
    
    def add_time(self, nr_hours, nr_minutes):
        final_time = (nr_minutes + self.minutes) + (nr_hours * 60) + self.hours * 60
        self.hours = (self.hours + nr_hours) + (nr_minutes + self.minutes) // 60
        self.minutes = (self.minutes + nr_minutes) % 60

        return final_time
    
    def diff_time(self, nr_hours, nr_minutes):
        if self.hours >= nr_hours:
            time_diff = (self.minutes + self.hours * 60) - (nr_minutes + nr_hours * 60)
        else:
            time_diff = (nr_minutes + nr_hours * 60) - (self.minutes + self.hours * 60)
        return time_diff
    
    def test(self):
        return f"ore: {self.hours}, minute: {self.minutes}"
    


clock = TimeConverter(hours=2, minutes=70)

print(clock.to_minutes())
print(clock.to_hours())
print(clock.add_time(nr_hours=1, nr_minutes=0))
print(f"timpul prezent: {clock.test()}")
print(clock.diff_time())
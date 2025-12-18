from datetime import datetime
import time

start_datetime = datetime.now()
print(start_datetime)

start_time = time.time() # Nr de secunde de la 1 Ianuarie 1970
print(start_time) 

time.sleep(5)

stop_datetime = datetime.now()
print(stop_datetime)

stop_time = time.time()
print(stop_time)

print()

print(start_datetime)
print(start_time) 
import math
print ("La distance entre deux points.")
x1= float(input("Donner le 1er point: "))
x2=float(input("Donner la 2eme point: "))
y1=float(input("Donner la 3eme point: "))
y2=float(input("Donner la 4eme point: " ))
distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
print(f"La distance est : {distance}.")

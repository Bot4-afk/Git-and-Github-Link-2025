class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def show(self):
        print(f"Coordonatele sunt: \n x:{self.x}, y:{self.y}")

    def move(self, move_x, move_y):
        self.x += move_x
        self.y += move_y

    def set_to_origin(self):
        self.x = 0
        self.y = 0

    def dist(self):
        if self.x >= self.y:
            print(f" Distanta dintre x si y: {self.x - self.y}")
        else:
            print(f" Distanta dintre y si x: {self.y - self.x}")
        

coord_x = int(input("Coordonata x este:\n"))
coord_y = int(input("Coordonata y este:\n"))

coord = Point(coord_x, coord_y)
coord.show()
command = input("Introduceti comanda(SHOW, MOVE, RESET_COORD, DIST) sau EXIT:\n")

while command != "EXIT":
    if command == "SHOW":
        coord.show()
    elif command == "MOVE":
        move_coord_x = int(input("Mutati coordonata x cu:\n"))
        move_coord_y = int(input("Mutati coordonata y cu:\n"))
        coord.move(move_coord_x, move_coord_y)
    elif command == "RESET_COORD":
        coord.set_to_origin()
        coord.show()
    elif command == "DIST":
        coord.dist()
    command = input("Introduceti comanda(SHOW, MOVE, RESET_COORD, DIST) sau EXIT:\n")
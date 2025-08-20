class Pieza:
    def __init__(self, color, posicion):
        self.color = color  # "blanco" o "negro"
        self.posicion = posicion  

    def capturar(self):
        print(f"La pieza {self.__class__.__name__} en {self.posicion} fue capturada.")

    def __str__(self):
        return f"{self.__class__.__name__} ({self.color}) en {self.posicion}"


class Peon(Pieza):
    def avanzar(self):
        print(f"El peón {self.color} en {self.posicion} avanza un paso.")


class Torre(Pieza):
    def mover(self):
        print(f"La torre {self.color} en {self.posicion} se mueve en línea recta.")


class Caballo(Pieza):
    def mover(self):
        print(f"El caballo {self.color} en {self.posicion} se mueve en 'L'.")


class Alfil(Pieza):
    def mover(self):
        print(f"El alfil {self.color} en {self.posicion} se mueve en diagonal.")


class Reina(Pieza):
    def mover(self):
        print(f"La reina {self.color} en {self.posicion} se mueve en cualquier dirección.")


class Rey(Pieza):
    def mover(self):
        print(f"El rey {self.color} en {self.posicion} se mueve un paso en cualquier dirección.")

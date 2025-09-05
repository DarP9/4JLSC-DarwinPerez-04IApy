import math

class FiguraGeometrica:
    def __init__(self):
        pass

    def descripcion(self):
        return "Soy una figura geometrica"

    def area(self):
        return 0


class Cuadrilatero(FiguraGeometrica):
    def __init__(self, base, altura):
        super().__init__()
        self.base = base
        self.altura = altura

    def descripcion(self):
        return "Cuadrilatero"

    def area(self):
        return self.base * self.altura


class Triangulo(FiguraGeometrica):
    def __init__(self, base, altura):
        super().__init__()
        self.base = base
        self.altura = altura

    def descripcion(self):
        return "Triangulo"

    def area(self):
        return (self.base * self.altura) / 2


class Circulo(FiguraGeometrica):
    def __init__(self, radio):
        super().__init__()
        self.radio = radio

    def descripcion(self):
        return "Circulo"

    def area(self):
        return math.pi * (self.radio ** 2)


def seleccionar_figura():
    print("Selecciona una figura geometrica")
    print("1. Cuadrilatero")
    print("2. Triangulo")
    print("3. Circulo")

    try:
        opcion = int(input("Ingrese un valor del 1 al 3: "))
    except ValueError:
        print("Error: Debe ingresar un numero.")
        return None

    if opcion == 1:
        return crear_cuadrilatero()
    elif opcion == 2:
        return crear_triangulo()
    elif opcion == 3:
        return crear_circulo()
    else:
        print("Opcion invalida.")
        return None


def crear_cuadrilatero():
    try:
        base = float(input("Ingrese el valor de la base: "))
        altura = float(input("Ingrese el valor de la altura: "))
        return Cuadrilatero(base, altura)
    except ValueError:
        print("Error: Ingrese valores numericos validos para el cuadrilatero.")
        return None


def crear_triangulo():
    try:
        base = float(input("Ingrese el valor de la base: "))
        altura = float(input("Ingrese el valor de la altura: "))
        return Triangulo(base, altura)
    except ValueError:
        print("Error: Ingrese valores numericos validos para el triangulo.")
        return None


def crear_circulo():
    try:
        radio = float(input("Ingrese el valor del radio: "))
        return Circulo(radio)
    except ValueError:
        print("Error: Ingrese un valor numerico valido para el circulo.")
        return None


def main():
    figura = seleccionar_figura()
    if figura:
        print(f"\nFigura: {figura.descripcion()}")
        print(f"Area: {figura.area():.2f}")


if __name__ == "__main__":
    main()


class Animal:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def hacer_sonido(self):
        print(f"{self.nombre} hace un sonido.")
    def mostrar_info(self):
        print(f"Nombre: {self.nombre}, Edad: {self.edad}")
class Perro(Animal):
    def __init__(self, nombre, edad, raza):
        super().__init__(nombre, edad)
        self.raza = raza

    def hacer_sonido(self):
        print(f"{self.nombre} dice: ¡Guau Guau!")

    def mostrar_info(self):
        super().mostrar_info()
        print(f"Raza: {self.raza}")

artion=Perro("Artion", 3, "Labrador")
artion.mostrar_info()
artion.hacer_sonido()


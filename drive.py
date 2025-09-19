# -------- CLASE PADRE --------
class Elemento:
    def __init__(self, nombre):
        self.nombre = nombre

    def mostrar_info(self):
        print(f"Elemento: {self.nombre}")


# -------- CLASE HIJA: ARCHIVO --------
class Archivo(Elemento):
    def __init__(self, nombre, tamaño):
        super().__init__(nombre)  # Hereda nombre
        self.tamaño = tamaño      # Atributo propio

    def mostrar_info(self):
        print(f"Archivo: {self.nombre}, Tamaño: {self.tamaño} MB")


# -------- CLASE HIJA: CARPETA --------
class Carpeta(Elemento):
    def __init__(self, nombre, descripcion):
        super().__init__(nombre)   # Hereda nombre
        self.descripcion = descripcion  # Atributo propio

    def mostrar_info(self):
        print(f"Carpeta: {self.nombre}, Descripción: {self.descripcion}")


# -------- CLASE USUARIO --------
class Usuario:
    def __init__(self, nombre, correo):
        self.nombre = nombre
        self.correo = correo

    def mostrar_info(self):
        print(f"Usuario: {self.nombre}, Correo: {self.correo}")




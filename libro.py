"""
Semana 2 - Taller Práctico: Mi primer modelo orientado a objetos en Python
Autor: Nathaly Lizbeth Sarango Troncos
Objeto del mundo real representado: un Libro de biblioteca
"""


class Libro:
    """Representa un libro que puede ser prestado y devuelto."""

    def __init__(self, titulo, autor, paginas, disponible=True):
        # Atributos
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
        self.disponible = disponible

    # Método 1: mostrar la información del libro
    def mostrar_informacion(self):
        estado = "Disponible" if self.disponible else "Prestado"
        print(f"Título: {self.titulo}")
        print(f"Autor: {self.autor}")
        print(f"Páginas: {self.paginas}")
        print(f"Estado: {estado}")
        print("-" * 30)

    # Método 2: prestar el libro
    def prestar(self):
        if self.disponible:
            self.disponible = False
            print(f"Has prestado el libro '{self.titulo}'.")
        else:
            print(f"El libro '{self.titulo}' no está disponible.")

    # Método 3: devolver el libro
    def devolver(self):
        if not self.disponible:
            self.disponible = True
            print(f"Has devuelto el libro '{self.titulo}'.")
        else:
            print(f"El libro '{self.titulo}' ya estaba en la biblioteca.")


# Programa principal
if __name__ == "__main__":
    # Creación de dos objetos diferentes a partir de la clase
    libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 471)
    libro2 = Libro("El principito", "Antoine de Saint-Exupéry", 96)

    print("=== Información inicial ===")
    libro1.mostrar_informacion()
    libro2.mostrar_informacion()

    print("=== Operaciones ===")
    libro1.prestar()
    libro1.prestar()  # intento de prestar un libro ya prestado
    libro2.devolver()  # intento de devolver un libro que no estaba prestado

    print("\n=== Información final ===")
    libro1.mostrar_informacion()
    libro2.mostrar_informacion()

    libro1.devolver()

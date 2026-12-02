class GrafoLibros:
    def __init__(self):
        self.adyacencia = {}

    def agregar_libro(self, isbn):
        self.adyacencia.setdefault(isbn, [])

    def relacionar(self, isbn, isbn_relacionado):
        if isbn not in self.adyacencia:
            raise KeyError("Libro no encontrado")
        if isbn_relacionado not in self.adyacencia:
            raise KeyError("Libro relacionado no encontrado")
        if isbn == isbn_relacionado:
            raise ValueError("Un libro no puede relacionarse consigo mismo")

        if isbn_relacionado not in self.adyacencia[isbn]:
            self.adyacencia[isbn].append(isbn_relacionado)
            self.adyacencia[isbn_relacionado].append(isbn)

    def relacionados(self, isbn):
        if isbn not in self.adyacencia:
            raise KeyError("Libro no encontrado")
        return list(self.adyacencia[isbn])

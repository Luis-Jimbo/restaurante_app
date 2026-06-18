# Carpeta: modelos | Archivo: producto.py

class Producto:
    def __init__(self, nombre, precio, categoria):
        """Constructor para definir las características de un producto."""
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria  # Ejemplo: 'Plato Fuerte', 'Bebida', 'Postre'

    def __str__(self):
        """Representación en texto del producto."""
        return f"[{self.categoria}] {self.nombre} - ${self.precio:.2f}"
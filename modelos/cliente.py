# Carpeta: modelos | Archivo: cliente.py

class Cliente:
    def __init__(self, nombre, mesa):
        """Constructor para registrar al cliente y su mesa."""
        self.nombre = nombre
        self.mesa = mesa
        self.pedido = []  # Lista vacía donde guardaremos sus productos consumidos

    def agregar_al_pedido(self, producto):
        """Método para añadir un plato o bebida al pedido del cliente."""
        self.pedido.append(producto)

    def calcular_total(self):
        """Método para sumar los precios de todos los productos de su pedido."""
        total = sum(prod.precio for prod in self.pedido)
        return total

    def __str__(self):
        """Representación en texto del cliente."""
        return f"Cliente: {self.nombre} | Mesa: {self.mesa}"
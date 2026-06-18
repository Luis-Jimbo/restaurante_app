# Carpeta: servicios | Archivo: restaurante.py

class Restaurante:
    def __init__(self, nombre):
        """Constructor que inicializa el restaurante con listas vacías."""
        self.nombre = nombre
        self.menu_productos = []
        self.clientes_activos = []

    def registrar_producto(self, producto):
        """Agrega un producto al menú del restaurante."""
        self.menu_productos.append(producto)
        print(f"✔ Producto registrado en el menú: {producto.nombre}")

    def registrar_cliente(self, cliente):
        """Registra un cliente en una mesa."""
        self.clientes_activos.append(cliente)
        print(f"✔ Cliente asignado: {cliente.nombre} en Mesa {cliente.mesa}")

    def mostrar_menu(self):
        """Muestra de forma organizada todos los productos disponibles."""
        print(f"\n--- MENÚ DE {self.nombre.upper()} ---")
        if not self.menu_productos:
            print("El menú está vacío.")
        for prod in self.menu_productos:
            print(prod)
        print("-" * 30)

    def mostrar_estado_mesas(self):
        """Muestra los clientes actuales, lo que pidieron y su cuenta total."""
        print(f"\n--- ESTADO DE MESAS - {self.nombre} ---")
        for cli in self.clientes_activos:
            print(f"\n{cli}")
            print("  Productos pedidos:")
            for prod in cli.pedido:
                print(f"    - {prod.nombre} (${prod.precio:.2f})")
            print(f"  TOTAL A PAGAR: ${cli.calcular_total():.2f}")
        print("=" * 40)
# Archivo: main.py (Punto de arranque del programa)

# Importamos las clases necesarias desde sus respectivas carpetas
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

if __name__ == "__main__":
    print("=== SISTEMA DE GESTIÓN DE RESTAURANTE ===\n")

    # 1. Creamos la instancia del restaurante
    mi_restaurante = Restaurante("Restaurante El Buen Sabor")

    # 2. Creamos los productos para el menú
    plato1 = Producto("Seco de Pollo", 4.50, "Plato Fuerte")
    plato2 = Producto("Ceviche de Camarón", 6.00, "Plato Fuerte")
    bebida1 = Producto("Jugo Natural de Mora", 1.50, "Bebida")
    postre1 = Producto("Tres Leches", 2.50, "Postre")

    # 3. Registramos los productos en el restaurante
    print("--- Registrando Menú ---")
    mi_restaurante.registrar_producto(plato1)
    mi_restaurante.registrar_producto(plato2)
    mi_restaurante.registrar_producto(bebida1)
    mi_restaurante.registrar_producto(postre1)

    # 4. Mostramos el menú completo
    mi_restaurante.mostrar_menu()

    # 5. Registramos clientes en sus respectivas mesas
    print("\n--- Atendiendo Clientes ---")
    cliente1 = Cliente("Carlos Mendoza", 4)
    cliente2 = Cliente("Ana Palacios", 2)
    
    mi_restaurante.registrar_cliente(cliente1)
    mi_restaurante.registrar_cliente(cliente2)

    # 6. Agregamos platos al pedido de cada cliente
    cliente1.agregar_al_pedido(plato1)
    cliente1.agregar_al_pedido(bebida1)
    
    cliente2.agregar_al_pedido(plato2)
    cliente2.agregar_al_pedido(postre1)
    cliente2.agregar_al_pedido(bebida1)

    # 7. Mostramos las cuentas finales organizadas
    mi_restaurante.mostrar_estado_mesas()
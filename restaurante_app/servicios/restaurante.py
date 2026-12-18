"""
Módulo: servicios/restaurante.py
Estudiante: Joel Alexander Zavala Pachay

Define la clase Restaurante, el servicio principal del sistema.

Responsabilidad: administrar las colecciones de productos y clientes
y coordinar las operaciones entre ellos (atender un pedido, calcular
las ventas). Los modelos solo cuidan sus propios datos; la lógica que
relaciona a varios objetos vive aquí.
"""


class Restaurante:
    """Gestiona la carta, los clientes y las ventas del restaurante."""

    def __init__(self, nombre, ciudad):
        # Constructor: datos del local y listas vacías que se llenarán
        # con objetos Producto y Cliente durante la ejecución.
        self.nombre = nombre
        self.ciudad = ciudad
        self.productos = []
        self.clientes = []
        self.total_ventas = 0.0
        self.pedidos_atendidos = 0

    # ---------------- Registro de objetos ----------------

    def agregar_producto(self, producto):
        """Agrega un objeto Producto a la carta."""
        self.productos.append(producto)
        print(f"  + Producto registrado: {producto}")

    def agregar_cliente(self, cliente):
        """Registra un objeto Cliente en el sistema."""
        self.clientes.append(cliente)
        print(f"  + Cliente registrado: {cliente}")

    # ---------------- Operaciones ----------------

    def buscar_producto(self, nombre):
        """Busca un producto por su nombre. Devuelve el objeto o None."""
        for producto in self.productos:
            if producto.nombre.lower() == nombre.lower():
                return producto
        return None

    def atender_pedido(self, cliente, nombre_producto, cantidad):
        """
        Atiende el pedido de un cliente.

        Usa a los dos modelos: verifica las porciones del Producto,
        aplica el descuento del Cliente, descuenta el inventario y
        registra la venta.
        """
        producto = self.buscar_producto(nombre_producto)

        if producto is None:
            print(f"  [X] {nombre_producto} no está en la carta.")
            return

        if producto.porciones == 0:
            print(f"  [X] {producto.nombre} está agotado. "
                  f"No se atendió a {cliente.nombre}.")
            return

        if not producto.esta_disponible(cantidad):
            print(f"  [X] {cliente.nombre} pidió {cantidad} x {producto.nombre}, "
                  f"pero solo quedan {producto.porciones} porciones.")
            return

        subtotal = producto.calcular_subtotal(cantidad)
        descuento = subtotal * cliente.obtener_descuento() / 100
        total = subtotal - descuento

        producto.descontar_porciones(cantidad)
        cliente.registrar_consumo(total)
        self.total_ventas += total
        self.pedidos_atendidos += 1

        print(f"  [OK] {cliente.nombre}: {cantidad} x {producto.nombre} "
              f"= ${subtotal:.2f} - desc. ${descuento:.2f} -> paga ${total:.2f}")

    # ---------------- Reportes en consola ----------------

    def mostrar_carta(self):
        """Muestra todos los productos con su precio y porciones disponibles."""
        print(f"\n{'PRODUCTO':<24} {'TIPO':<8} {'PRECIO':>7}   DISPONIBLE")
        print("-" * 60)
        for producto in self.productos:
            print(producto.mostrar_informacion())

    def mostrar_clientes(self):
        """Muestra los datos y el consumo de cada cliente registrado."""
        print()
        for cliente in self.clientes:
            print(cliente.mostrar_informacion())

    def mostrar_resumen(self):
        """Muestra el resumen de ventas del día."""
        print(f"\nPedidos atendidos : {self.pedidos_atendidos}")
        print(f"Total vendido     : ${self.total_ventas:.2f}")

    def __str__(self):
        return (f"{self.nombre} - {self.ciudad} | "
                f"{len(self.productos)} productos, {len(self.clientes)} clientes")

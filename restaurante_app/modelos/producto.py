"""
Módulo: modelos/producto.py
Estudiante: Joel Alexander Zavala Pachay

Define la clase Producto, que representa un plato, una bebida o un
postre que se vende en el restaurante.

Responsabilidad: guardar los datos de UN producto y las acciones que
afectan solo a ese producto (consultar y descontar sus porciones).
No sabe nada de clientes ni de ventas: eso lo gestiona el servicio.
"""


class Producto:
    """Representa un producto de la carta del restaurante."""

    def __init__(self, nombre, tipo, precio, porciones):
        # Constructor: se ejecuta al crear cada objeto Producto
        # y guarda sus datos como atributos de instancia.
        self.nombre = nombre          # Ej.: "Ceviche de camarón"
        self.tipo = tipo              # "Plato", "Bebida" o "Postre"
        self.precio = precio          # Precio unitario en dólares
        self.porciones = porciones    # Porciones disponibles en cocina

    def esta_disponible(self, cantidad):
        """Indica si hay suficientes porciones para atender la cantidad pedida."""
        return self.porciones >= cantidad

    def descontar_porciones(self, cantidad):
        """Resta las porciones vendidas del inventario del producto."""
        self.porciones -= cantidad

    def calcular_subtotal(self, cantidad):
        """Devuelve el valor a pagar por cierta cantidad de este producto."""
        return self.precio * cantidad

    def mostrar_informacion(self):
        """Devuelve una ficha completa del producto para la carta."""
        if self.porciones > 0:
            estado = f"{self.porciones} porciones"
        else:
            estado = "AGOTADO"
        return f"{self.nombre:<24} {self.tipo:<8} ${self.precio:>6.2f}   {estado}"

    def __str__(self):
        # Método especial: define cómo se ve el objeto al usar print()
        # o al convertirlo a texto con str().
        return f"{self.nombre} (${self.precio:.2f})"

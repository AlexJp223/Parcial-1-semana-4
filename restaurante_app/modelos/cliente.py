"""
Módulo: modelos/cliente.py
Estudiante: Joel Alexander Zavala Pachay

Define la clase Cliente, que representa a una persona que consume en
el restaurante.

Responsabilidad: guardar los datos de UN cliente, saber si tiene
descuento por ser cliente frecuente y llevar la cuenta de lo que ha
consumido.
"""


class Cliente:
    """Representa a un cliente del restaurante."""

    # Porcentaje de descuento que reciben los clientes frecuentes.
    # Es un atributo de clase: es el mismo valor para todos los clientes.
    DESCUENTO_FRECUENTE = 10

    def __init__(self, nombre, cedula, telefono, es_frecuente=False):
        # Constructor: guarda los datos personales del cliente.
        self.nombre = nombre
        self.cedula = cedula
        self.telefono = telefono
        self.es_frecuente = es_frecuente   # True si tiene tarjeta de cliente frecuente
        self.total_consumido = 0.0         # Empieza sin consumo

    def obtener_descuento(self):
        """Devuelve el porcentaje de descuento que le corresponde al cliente."""
        if self.es_frecuente:
            return Cliente.DESCUENTO_FRECUENTE
        return 0

    def registrar_consumo(self, monto):
        """Suma un monto ya pagado al total consumido por el cliente."""
        self.total_consumido += monto

    def mostrar_informacion(self):
        """Devuelve una ficha con todos los datos del cliente."""
        if self.es_frecuente:
            categoria = f"Frecuente (-{Cliente.DESCUENTO_FRECUENTE}%)"
        else:
            categoria = "Regular"
        return (f"{self.nombre:<18} C.I. {self.cedula}   Tel. {self.telefono}   "
                f"{categoria:<17} Consumo: ${self.total_consumido:.2f}")

    def __str__(self):
        # Representación corta del cliente como texto.
        return f"{self.nombre} (C.I. {self.cedula})"

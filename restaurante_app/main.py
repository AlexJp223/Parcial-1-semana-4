"""
Archivo principal: main.py
Estudiante: Joel Alexander Zavala Pachay

Punto de arranque del sistema de gestión de restaurante.
Aquí solo se coordina la ejecución: se importan las clases, se crean
los objetos, se registran en el servicio y se muestran los resultados.

Ejecutar desde la carpeta restaurante_app:
    python main.py
"""

# Importaciones: cada clase vive en su propio módulo.
# modelos -> entidades del sistema | servicios -> lógica de gestión
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def titulo(texto):
    """Imprime un encabezado para separar cada sección en consola."""
    print("\n" + "=" * 60)
    print(f" {texto}")
    print("=" * 60)


# 1. Crear el servicio principal
restaurante = Restaurante("Cevichería Brisa del Mar", "Guayaquil")

# 2. Crear objetos Producto (nombre, tipo, precio, porciones)
ceviche = Producto("Ceviche de camarón", "Plato", 8.50, 10)
bolon = Producto("Bolón de verde", "Plato", 3.25, 15)
arroz_marinero = Producto("Arroz marinero", "Plato", 9.75, 2)
limonada = Producto("Limonada", "Bebida", 1.75, 20)
cocada = Producto("Cocada", "Postre", 1.50, 0)   # Ya no queda en cocina

# 3. Crear objetos Cliente (nombre, cédula, teléfono, ¿frecuente?)
cliente1 = Cliente("María Torres", "0923456781", "0991234567", es_frecuente=True)
cliente2 = Cliente("Pedro Vera", "0912345678", "0987654321")

# 4. Agregar los objetos al servicio
titulo("REGISTRO DE DATOS")
for producto in [ceviche, bolon, arroz_marinero, limonada, cocada]:
    restaurante.agregar_producto(producto)
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

print(f"\n{restaurante}")   # Usa __str__ de Restaurante

# 5. Mostrar la carta antes de atender
titulo("CARTA DEL DÍA")
restaurante.mostrar_carta()

# 6. Atender pedidos (incluye casos que el sistema debe rechazar)
titulo("PEDIDOS")
restaurante.atender_pedido(cliente1, "Ceviche de camarón", 2)
restaurante.atender_pedido(cliente1, "Limonada", 2)
restaurante.atender_pedido(cliente2, "Bolón de verde", 1)
restaurante.atender_pedido(cliente2, "Arroz marinero", 3)   # Solo hay 2
restaurante.atender_pedido(cliente2, "Arroz marinero", 2)
restaurante.atender_pedido(cliente2, "Cocada", 1)           # Agotado
restaurante.atender_pedido(cliente1, "Encebollado", 1)      # No está en la carta

# 7. Mostrar la información actualizada
titulo("CARTA ACTUALIZADA")
restaurante.mostrar_carta()

titulo("CLIENTES")
restaurante.mostrar_clientes()

titulo("RESUMEN DEL DÍA")
restaurante.mostrar_resumen()

# Tarea Semana 4: Organización modular de un proyecto Python con POO

**Estudiante:** Joel Alexander Zavala Pachay
**Asignatura:** Programación Orientada a Objetos

## Descripción del sistema

Sistema básico de gestión para la **Cevichería Brisa del Mar**, desarrollado en Python con Programación Orientada a Objetos y organizado en módulos.

El sistema permite:

- Registrar los productos de la carta (platos, bebidas y postres) con su precio y las porciones disponibles en cocina.
- Registrar clientes, diferenciando entre clientes **regulares** y **frecuentes** (estos últimos reciben 10 % de descuento).
- Atender pedidos: el sistema verifica que el producto exista y que haya porciones suficientes, aplica el descuento si corresponde, descuenta el inventario y suma la venta.
- Mostrar en consola la carta (antes y después de los pedidos), los clientes con su consumo y el resumen de ventas del día.

## Estructura del proyecto

```
Repositorio GitHub (Parcial-1-semana-4)
├── restaurante_app/
│   ├── modelos/
│   │   ├── producto.py      -> clase Producto
│   │   └── cliente.py       -> clase Cliente
│   ├── servicios/
│   │   └── restaurante.py   -> clase Restaurante
│   └── main.py              -> punto de arranque
└── README.md
```

| Carpeta / archivo | Responsabilidad |
|---|---|
| `modelos/` | Contiene las **entidades** del sistema. Cada clase guarda sus propios datos y las acciones que solo la afectan a ella. |
| `servicios/` | Contiene la **lógica de gestión**: administra las listas de objetos y coordina las operaciones que involucran a varias clases. |
| `main.py` | **Punto de arranque**: importa las clases, crea los objetos, los registra en el servicio y muestra los resultados. No contiene lógica de negocio. |

### Clases implementadas

**`Producto`** (`modelos/producto.py`): representa un plato, bebida o postre.

- Atributos: `nombre`, `tipo`, `precio`, `porciones`
- Métodos: `esta_disponible(cantidad)`, `descontar_porciones(cantidad)`, `calcular_subtotal(cantidad)`, `mostrar_informacion()`, `__str__()`

**`Cliente`** (`modelos/cliente.py`): representa a la persona que consume en el restaurante.

- Atributo de clase: `DESCUENTO_FRECUENTE = 10`
- Atributos: `nombre`, `cedula`, `telefono`, `es_frecuente`, `total_consumido`
- Métodos: `obtener_descuento()`, `registrar_consumo(monto)`, `mostrar_informacion()`, `__str__()`

**`Restaurante`** (`servicios/restaurante.py`): servicio principal que gestiona el sistema.

- Atributos: `nombre`, `ciudad`, `productos` (lista), `clientes` (lista), `total_ventas`, `pedidos_atendidos`
- Métodos: `agregar_producto()`, `agregar_cliente()`, `buscar_producto()`, `atender_pedido()`, `mostrar_carta()`, `mostrar_clientes()`, `mostrar_resumen()`, `__str__()`

### Comunicación entre módulos

`main.py` se comunica con los demás archivos mediante importaciones:

```python
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante
```

El servicio no necesita importar los modelos: recibe los objetos ya creados desde `main.py` y usa sus métodos. Por ejemplo, `atender_pedido()` llama a `producto.esta_disponible()`, `cliente.obtener_descuento()` y `producto.descontar_porciones()`.

## Ejecución

Requisito: Python 3.

```bash
cd restaurante_app
python main.py
```

### Salida en consola (fragmento)

```
============================================================
 PEDIDOS
============================================================
  [OK] María Torres: 2 x Ceviche de camarón = $17.00 - desc. $1.70 -> paga $15.30
  [OK] María Torres: 2 x Limonada = $3.50 - desc. $0.35 -> paga $3.15
  [OK] Pedro Vera: 1 x Bolón de verde = $3.25 - desc. $0.00 -> paga $3.25
  [X] Pedro Vera pidió 3 x Arroz marinero, pero solo quedan 2 porciones.
  [OK] Pedro Vera: 2 x Arroz marinero = $19.50 - desc. $0.00 -> paga $19.50
  [X] Cocada está agotado. No se atendió a Pedro Vera.
  [X] Encebollado no está en la carta.

============================================================
 CLIENTES
============================================================

María Torres       C.I. 0923456781   Tel. 0991234567   Frecuente (-10%)  Consumo: $18.45
Pedro Vera         C.I. 0912345678   Tel. 0987654321   Regular           Consumo: $22.75

============================================================
 RESUMEN DEL DÍA
============================================================

Pedidos atendidos : 4
Total vendido     : $41.20
```

## Reflexión: importancia de modularizar y separar responsabilidades

Al dividir el proyecto en módulos, cada archivo tiene un propósito claro. `Producto` solo sabe de sí mismo: su precio y cuántas porciones quedan. `Cliente` solo sabe sus datos y si le corresponde un descuento. `Restaurante` es quien los relaciona al atender un pedido. `main.py` únicamente pone el sistema en marcha. Gracias a esto, cuando necesito cambiar algo sé exactamente dónde hacerlo: si el descuento de los clientes frecuentes sube al 15 %, modifico una sola línea en `cliente.py` sin tocar el resto del programa.

Separar responsabilidades también hace que el código sea más fácil de leer, probar y ampliar. Si el restaurante quisiera agregar meseros o facturas, bastaría con crear nuevas clases en `modelos/` y nuevos métodos en el servicio, sin reescribir lo que ya funciona. Además, las clases se pueden reutilizar: `Producto` serviría igual en un sistema de inventario. En un equipo, cada integrante podría trabajar en un módulo distinto sin interferir con los demás. En resumen, modularizar convierte un programa que solo funciona en uno que también se puede mantener a medida que crece.

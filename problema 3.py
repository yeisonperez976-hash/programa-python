# Nombre del estudiante: Yeison Perez Suarez
# Grupo: 213022_779
# Curso: Fundamentos de programación
# Código fuente: autoría propia


# Lista de artículos del inventario.
# Cada artículo contiene: código, nombre, stock actual y stock mínimo.
articulos = [
    ("A213", "zapato", 5, 2),
    ("A214", "camisa", 4, 2),
    ("A215", "pantalon", 1, 3),
    ("A216", "chaqueta", 4, 2),
    ("A217", "botas", 1, 2)
]


# Función que calcula cuántas unidades se deben pedir.
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):

    # Si el stock actual es menor al mínimo, calcula la diferencia.
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        # Si hay suficiente stock, no se necesita pedir unidades.
        return 0


# Muestra el título del informe en pantalla.
print("informe de restablesimiento de inventario")
print("----------------------------------------")


# Recorre cada artículo de la lista.
for articulo in articulos:

    # Extrae el nombre, el stock actual y el stock mínimo.
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # Llama a la función para calcular la cantidad a pedir.
    cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

    # Muestra el nombre del artículo y las unidades que se deben pedir.
    print(f"Articulo: {nombre}, pedir {cantidad} unidades")

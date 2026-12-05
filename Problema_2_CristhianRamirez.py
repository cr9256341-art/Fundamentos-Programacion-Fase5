
# Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Problema 2 - Promoción de productos de un restaurante

# R1. Creación de la matriz de productos
productos = [
    ["Churrasco", "Platos fuertes", 38000],
    ["Pechuga a la plancha", "Platos fuertes", 30000],
    ["Bandeja paisa", "Platos fuertes", 25000],
    ["Arroz con pollo", "Platos fuertes", 22000],
    ["Hamburguesa especial", "Comidas rápidas", 28000],
    ["Limonada natural", "Bebidas", 7000],
    ["Jugo de mora", "Bebidas", 8000],
    ["Brownie con helado", "Postres", 12000]
]

# R2. Definición de los parámetros de promoción
categoria_objetivo = "Platos fuertes"
umbral = 25000
descuento = 0.15

# R3. Función para calcular el precio final
def calcular_precio_final(categoria, precio_base,
                          categoria_objetivo, umbral, descuento):

    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base * (1 - descuento)
    else:
        precio_final = precio_base

    return precio_final

# Encabezado del informe
print("=" * 65)
print("       INFORME DE PROMOCIONES DEL RESTAURANTE")
print("=" * 65)
print(f"Categoría objetivo: {categoria_objetivo}")
print(f"Umbral de precio: ${umbral:,.0f}")
print(f"Descuento: {descuento * 100:.0f}%")
print("-" * 65)
print(f"{'Producto':<30}{'Precio base':>17}{'Precio final':>18}")
print("-" * 65)

# R4. Recorrido de la matriz de productos
i = 0

while i < len(productos):

    nombre = productos[i][0]
    categoria = productos[i][1]
    precio_base = productos[i][2]

    precio_final = calcular_precio_final(
        categoria, precio_base,
        categoria_objetivo, umbral, descuento
    )

    # R5. Presentación de los resultados
    print(f"{nombre:<30}{precio_base:>17,.0f}{precio_final:>18,.0f}")

    i = i + 1

print("=" * 65)
print("Fin del informe de promociones.")

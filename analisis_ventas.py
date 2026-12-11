import csv
from prettytable import PrettyTable

# Listas y acumuladores
registros = []
precios = []
total_unidades = 0
monto_total = 0

# Leer el archivo CSV
with open("ventas.csv", "r", encoding="utf-8-sig", newline="") as archivo:
    lector = csv.DictReader(archivo)

    for fila in lector:
        registros.append(fila)

        precio = float(fila["precio"])
        cantidad = int(fila["cantidad"])

        precios.append(precio)
        total_unidades += cantidad
        monto_total += precio * cantidad

# Mostrar los registros con PrettyTable
tabla = PrettyTable()
tabla.field_names = ["ID venta", "Producto", "Categoría", "Precio", "Cantidad"]

for fila in registros:
    tabla.add_row([
        fila["id_venta"],
        fila["producto"],
        fila["categoria"],
        f'RD$ {float(fila["precio"]):,.2f}',
        fila["cantidad"]
    ])

print("REGISTROS DE VENTAS")
print(tabla)

# Calcular y mostrar los resultados
cantidad_ventas = len(registros)
precio_promedio = sum(precios) / len(precios)
precio_minimo = min(precios)
precio_maximo = max(precios)

print("\nRESUMEN DE VENTAS")
print(f"Cantidad de ventas registradas: {cantidad_ventas}")
print(f"Total de unidades vendidas: {total_unidades}")
print(f"Monto total de las ventas: RD$ {monto_total:,.2f}")
print(f"Precio promedio de los productos: RD$ {precio_promedio:,.2f}")
print(f"Precio mínimo registrado: RD$ {precio_minimo:,.2f}")
print(f"Precio máximo registrado: RD$ {precio_maximo:,.2f}")

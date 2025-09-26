n = int(input("Ingrese la cantidad de productos: "))

cantidades = []
costos = []
total = 0

# Carga de datos
for i in range(n):
    cantidad = int(input(f"Ingrese cantidad del producto {i+1}: "))
    costo = float(input(f"Ingrese costo por unidad del producto {i+1}: "))
    cantidades.append(cantidad)
    costos.append(costo)
    total += cantidad * costo

# Resultado total
print(f"\nPrecio total de todos los productos: ${total:.2f}")

# Mostrar los productos que superan $1000
print("\nProductos cuyo total supera $1000:")
hay_superiores = False
for i in range(n):
    subtotal = cantidades[i] * costos[i]
    if subtotal > 1000:
        print(f"- Producto {i+1}: Cantidad={cantidades[i]}, Costo=${costos[i]:.2f}, Total=${subtotal:.2f}")
        hay_superiores = True

if not hay_superiores:
    print("Ningún producto supera los $1000.")
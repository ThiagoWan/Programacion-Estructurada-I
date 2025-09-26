precio1 = float(input("Ingrese precio por Kg del producto 1: "))
kg1 = float(input("Ingrese cantidad en Kg del producto 1: "))

precio2 = float(input("Ingrese precio por Kg del producto 2: "))
kg2 = float(input("Ingrese cantidad en Kg del producto 2: "))

precio3 = float(input("Ingrese precio por Kg del producto 3: "))
kg3 = float(input("Ingrese cantidad en Kg del producto 3: "))

total1 = precio1 * kg1
total2 = precio2 * kg2
total3 = precio3 * kg3
total = total1 + total2 + total3

print(f"Producto 1: ${total1:.2f}")
print(f"Producto 2: ${total2:.2f}")
print(f"Producto 3: ${total3:.2f}")
print(f"Total: ${total:.2f}")

if total > 100:
    descuento = total * 0.10
    total -= descuento
    print(f"Se aplicó un 10% de descuento. Nuevo total: ${total:.2f}")
vendedores = []
ventas = []

for i in range(15):
    vendedor = input(f"Ingrese nombre del vendedor {i+1}: ")
    venta = float(input(f"Ingrese venta en dólares del vendedor {vendedor}: "))
    vendedores.append(vendedor)
    ventas.append(venta)

mayor = max(ventas)
menor = min(ventas)
i_mayor = ventas.index(mayor)
i_menor = ventas.index(menor)

print(f"\nMayor venta: {vendedores[i_mayor]} con ${mayor} USD (${mayor*140:.2f} en pesos)")
print(f"Menor venta: {vendedores[i_menor]} con ${menor} USD (${menor*140:.2f} en pesos)")
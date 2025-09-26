CANT = [[0 for _ in range(15)] for _ in range(50)]
TOTAL = [0 for _ in range(15)]

for i in range(50):
    for j in range(15):
        CANT[i][j] = int(input(f"Ingrese cantidad del producto {i+1} vendida por vendedor {j+1}: "))
        TOTAL[j] += CANT[i][j]

mayor = max(TOTAL)
i_mayor = TOTAL.index(mayor)

print(f"\nEl vendedor con mayor venta es el vendedor {i_mayor+1} con {mayor} artículos vendidos.")